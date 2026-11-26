#!/usr/bin/env python3
"""Generate atomic BDD feature files + skeleton testdata from an OpenAPI spec.

Application-agnostic + heuristics-based. It maps each OpenAPI operation onto the GENERIC
Gherkin steps in bdd_suite/steps/api/generic_api.steps.ts (+ the single app step
`Given the API is available at base URL`). It never invents steps — every emitted line is
validated against ALLOWED_STEP_PATTERNS.

Matching the QA target format, it produces, per endpoint (path):
  * one <path_slug>.feature covering all the path's methods, with a **chained Background**
    (log in -> store token; create the parent resource -> store id) built from generic steps, and
  * one <path_slug>.json testdata file keyed by data_key (tag), resolved by the step lib's
    nested-key lookup.

Everything domain-specific is DERIVED from the spec (login endpoint, create endpoint, auth/tenant
headers, uuid/required fields) and can be overridden with an optional --config JSON sidecar:

  {
    "auth":      { "login_op": "POST /v1/auth/login", "token_field": "access_token",
                   "header_401": "Authorization", "invalid_token": "invalid-token" },
    "forbidden": { "header_403": "x-tenant-id", "invalid_value": "UNKNOWN-TENANT-99" },
    "resources": { "{id}": { "create_op": "POST /v1/enrollments", "id_field": "application_id" } }
  }

Usage:
    python API_Testing/demo_gainwell/src/generate_atomic_features.py \
        --spec enrollment-api-final.json [--config generator-config.json] [--mode drafts]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent          # API_Testing/demo_gainwell/src
DEMO_DIR = SCRIPT_DIR.parent                           # API_Testing/demo_gainwell
REPO_ROOT = DEMO_DIR.parent.parent                     # repo root (…/Api enhancements)
BDD_SUITE = DEMO_DIR / "bdd_suite"

HTTP_METHODS = ("get", "post", "put", "patch", "delete")

REASON = {
    "400": "bad_request", "401": "unauthorized", "403": "forbidden",
    "404": "not_found", "409": "conflict", "422": "unprocessable_entity", "500": "server_error",
}

TOKEN_NAMES = {"access_token", "accesstoken", "token", "id_token", "jwt", "bearer_token"}

# ── Allowed-step whitelist (verbatim from generic_api.steps.ts + the one app step) ────────────
ALLOWED_STEP_PATTERNS = [
    re.compile(r'^the API is available at base URL$'),
    re.compile(r'^I set header "[^"]*" to "[^"]*"$'),
    re.compile(r'^I use test data "[^"]*"$'),
    re.compile(r'^I send a "(GET|POST|PUT|PATCH|DELETE)" request to "[^"]*"$'),
    re.compile(r'^I store the response field "[^"]*" as "[^"]*"$'),
    re.compile(r'^the response status should be (\d+|<[^>]+>)$'),
    re.compile(r'^the response body should match expected values from test data$'),
    re.compile(r'^the response field "[^"]*" should be a valid UUID$'),
    re.compile(r'^the response field "[^"]*" should not be empty$'),
]
_KEYWORDS = ("Given ", "When ", "Then ", "And ", "But ")


def add_step(lines: list[str], line: str) -> None:
    body = line.strip()
    for kw in _KEYWORDS:
        if body.startswith(kw):
            body = body[len(kw):]
            break
    else:
        raise ValueError(f"Step line missing a Gherkin keyword: {line!r}")
    if not any(p.match(body) for p in ALLOWED_STEP_PATTERNS):
        raise ValueError(f"Generated step is not in the generic-step whitelist: {body!r}")
    lines.append(line)


def emit_block(lines: list[str], first_kw: str, steps: list[str], indent: str = "    ") -> None:
    for i, step in enumerate(steps):
        add_step(lines, f"{indent}{first_kw if i == 0 else 'And'} {step}")


# ── Spec / schema helpers ─────────────────────────────────────────────────────

def resolve_ref(spec: dict, ref: str):
    node = spec
    for part in ref.lstrip("#/").split("/"):
        node = node[part]
    return node


def deref(spec: dict, schema):
    while isinstance(schema, dict) and "$ref" in schema:
        schema = resolve_ref(spec, schema["$ref"])
    return schema


def request_schema(spec: dict, operation: dict):
    rb = operation.get("requestBody")
    if not rb:
        return None
    schema = rb.get("content", {}).get("application/json", {}).get("schema")
    return deref(spec, schema) if schema else None


def request_props(spec: dict, operation: dict) -> dict:
    schema = request_schema(spec, operation)
    return {k: deref(spec, v) for k, v in schema.get("properties", {}).items()} if schema else {}


def response_object_schema(spec: dict, operation: dict):
    resp = operation.get("responses", {}).get(success_status(operation), {})
    schema = resp.get("content", {}).get("application/json", {}).get("schema")
    return deref(spec, schema) if schema else None


def params_in(operation: dict, location: str) -> list:
    return [p for p in operation.get("parameters", []) if p.get("in") == location]


def success_status(operation: dict) -> str:
    codes = sorted(c for c in operation.get("responses", {}) if c.startswith("2"))
    return codes[0] if codes else "200"


def error_codes(operation: dict) -> list[str]:
    return sorted(c for c in operation.get("responses", {}) if c[:1] in ("4", "5"))


def is_plain_string(schema: dict) -> bool:
    """A single string type, not an enum, not a date/time format."""
    if not isinstance(schema, dict):
        return False
    if schema.get("enum"):
        return False
    if schema.get("type") != "string":
        return False
    return schema.get("format") not in ("date-time", "date", "time", "byte", "binary")


def first_uuid_field(spec: dict, schema) -> str | None:
    if not schema or schema.get("type") == "array":
        return None
    for fname, p in schema.get("properties", {}).items():
        pd = deref(spec, p)
        if pd.get("format") == "uuid" or (isinstance(p, dict) and p.get("format") == "uuid"):
            return fname
    return None


def token_field_of(spec: dict, schema) -> str | None:
    if not schema or schema.get("type") == "array":
        return None
    for fname in schema.get("properties", {}):
        low = fname.lower()
        if low in TOKEN_NAMES or low.endswith("token") or low.endswith("_token"):
            return fname
    return None


def required_field_assertions(spec: dict, schema) -> list[tuple[str, str]]:
    """[(field, 'uuid'|'string')] for the success object's required (or all) props."""
    if not schema or schema.get("type") == "array":
        return []
    props = schema.get("properties", {})
    required = schema.get("required") or list(props.keys())
    out = []
    for fname in required:
        p = props.get(fname)
        if p is None:
            continue
        pd = deref(spec, p)
        fmt = pd.get("format") or (p.get("format") if isinstance(p, dict) else None)
        if fmt == "uuid":
            out.append((fname, "uuid"))
        elif is_plain_string(pd):
            out.append((fname, "string"))
    return out


def empty_value(prop: dict):
    t = prop.get("type", "string")
    if isinstance(t, list):  # OpenAPI 3.1 union, e.g. ["null", "string"] -> first non-null
        non_null = [x for x in t if x != "null"]
        t = non_null[0] if non_null else "string"
    return {"integer": 0, "number": 0, "boolean": False, "array": [], "object": {}}.get(t, "")


def make_testdata(body_props: dict, expected_status: str | None) -> dict:
    request = {name: empty_value(prop) for name, prop in body_props.items()}
    expected = {} if expected_status is None else {"status": int(expected_status)}
    return {"request": request, "expected_response": expected}


# ── Naming helpers ─────────────────────────────────────────────────────────────

def _slug(text: str) -> str:
    return re.sub(r'[^0-9a-zA-Z]+', '_', text).strip("_").lower()


def path_slug(path: str) -> str:
    parts = []
    for seg in path.strip("/").split("/"):
        if not seg:
            continue
        m = re.fullmatch(r'\{(.+)\}', seg)
        parts.append(f"by_{m.group(1)}" if m else seg)
    return _slug("_".join(parts))


def op_slug(path: str, method: str) -> str:
    return f"{path_slug(path)}_{method.lower()}"


def resource_tag(path: str) -> str:
    segs = [s for s in path.strip("/").split("/")
            if s and not re.fullmatch(r'v\d+', s) and not s.startswith("{")]
    if not segs:
        return "api"
    tag = _slug(segs[0])
    return tag[:-1] if tag.endswith("s") else tag


def first_path_param(path: str) -> str | None:
    for s in path.strip("/").split("/"):
        m = re.fullmatch(r'\{(.+)\}', s)
        if m:
            return m.group(1)
    return None


def collection_path_for(path: str) -> str | None:
    segs = path.strip("/").split("/")
    for i, s in enumerate(segs):
        if s.startswith("{"):
            return "/" + "/".join(segs[:i]) if i else None
    return None


def format_table(headers: list[str], rows: list[list[str]]) -> list[str]:
    all_rows = [headers] + rows
    widths = [max(len(str(r[i])) for r in all_rows) for i in range(len(headers))]
    def fmt(r):
        return "      | " + " | ".join(str(r[i]).ljust(widths[i]) for i in range(len(headers))) + " |"
    return [fmt(headers)] + [fmt(r) for r in rows]


# ── Inference (all overridable via --config) ───────────────────────────────────

def parse_op_ref(ref: str) -> tuple[str, str]:
    method, path = ref.split(None, 1)
    return method.strip().lower(), path.strip()


def requires_auth(operation: dict, global_security) -> bool:
    if "security" in operation:
        return bool(operation["security"])
    return bool(global_security)


def detect_login(spec: dict, cfg: dict) -> dict | None:
    acfg = cfg.get("auth", {})
    if acfg.get("login_op"):
        method, path = parse_op_ref(acfg["login_op"])
        op = spec.get("paths", {}).get(path, {}).get(method, {})
        tf = acfg.get("token_field") or token_field_of(spec, response_object_schema(spec, op)) or "access_token"
        return {"path": path, "method": method, "token_field": tf}
    candidates = []
    for path, item in spec.get("paths", {}).items():
        for method, op in item.items():
            if method.lower() not in HTTP_METHODS:
                continue
            tf = token_field_of(spec, response_object_schema(spec, op))
            if tf:
                candidates.append((0 if method.lower() == "post" else 1, path, method.lower(), tf))
    if not candidates:
        return None
    candidates.sort(key=lambda c: c[0])
    _, path, method, tf = candidates[0]
    return {"path": path, "method": method, "token_field": tf}


def detect_create(spec: dict, path: str, cfg: dict) -> dict | None:
    param = first_path_param(path)
    if not param:
        return None
    entry = cfg.get("resources", {}).get("{" + param + "}") or cfg.get("resources", {}).get(param)
    if entry and entry.get("create_op"):
        method, cpath = parse_op_ref(entry["create_op"])
        op = spec.get("paths", {}).get(cpath, {}).get(method, {})
        idf = entry.get("id_field") or first_uuid_field(spec, response_object_schema(spec, op)) or "id"
        return {"collection_path": cpath, "id_field": idf, "param_name": param}
    cpath = collection_path_for(path)
    if not cpath:
        return None
    citem = spec.get("paths", {}).get(cpath, {})
    post_op = next((o for m, o in citem.items() if m.lower() == "post"), None)
    if post_op is None:
        return None
    idf = first_uuid_field(spec, response_object_schema(spec, post_op))
    if not idf:
        return None
    return {"collection_path": cpath, "id_field": idf, "param_name": param}


def auth_perturbation(spec: dict, cfg: dict) -> tuple[str, str]:
    acfg = cfg.get("auth", {})
    hdr = acfg.get("header_401")
    if not hdr:
        for s in spec.get("components", {}).get("securitySchemes", {}).values():
            if s.get("type") == "http" and str(s.get("scheme", "")).lower() == "bearer":
                hdr = "Authorization"
                break
            if s.get("type") == "apiKey" and s.get("in") == "header":
                hdr = s.get("name")
                break
    return hdr or "Authorization", acfg.get("invalid_token", "invalid-token")


def forbidden_perturbation(operation: dict, cfg: dict, auth_hdr: str):
    """Return (header, invalid_value, group_label, col) or (None, ...) if no header to perturb."""
    fcfg = cfg.get("forbidden", {})
    hdr = fcfg.get("header_403")
    if not hdr:
        for p in params_in(operation, "header"):
            if p.get("name", "").lower() != auth_hdr.lower():
                hdr = p["name"]
                break
    if not hdr:
        return None, None, None, None
    col = _slug(hdr)
    if col.startswith("x_"):
        col = col[2:]                      # x-tenant-id -> tenant_id
    label = col[:-3] if col.endswith("_id") else col   # tenant_id -> tenant
    return hdr, fcfg.get("invalid_value", "INVALID"), (label or "forbidden"), col


def negative_groups(operation: dict, cfg: dict, auth_hdr: str, auth_invalid: str):
    codes = error_codes(operation)
    tenant = [c for c in codes if c == "403"]
    auth = [c for c in codes if c == "401"]
    other = [c for c in codes if c not in ("401", "403")]
    groups = []
    if tenant:
        hdr, val, label, col = forbidden_perturbation(operation, cfg, auth_hdr)
        if hdr:
            groups.append((label, f'I set header "{hdr}" to "<{col}>"', col, val, tenant))
        else:
            other = sorted(other + tenant)
    if auth:
        groups.append(("auth", f'I set header "{auth_hdr}" to "<auth>"', "auth", auth_invalid, auth))
    if other:
        groups.append(("payload", None, None, None, other))
    return groups


def happy_store_steps(spec: dict, path: str, method: str, resp_schema, login) -> list[tuple[str, str]]:
    if not resp_schema or resp_schema.get("type") == "array":
        return []
    if login and login["path"] == path and login["method"] == method:
        return [(login["token_field"], "access_token")]        # login op stores the token
    if method == "post" and not first_path_param(path):        # collection create stores its uuid as id
        uuidf = first_uuid_field(spec, resp_schema)
        if uuidf:
            return [(uuidf, "id")]
    return []


# ── Feature assembly ───────────────────────────────────────────────────────────

def build_background(spec, path, path_item, cfg, login, global_security) -> list[str]:
    lines = ["  Background:"]
    add_step(lines, "    Given the API is available at base URL")

    methods = [m for m in path_item if m.lower() in HTTP_METHODS]
    needs_auth = any(requires_auth(path_item[m], global_security) for m in methods)
    is_login_path = bool(login) and login["path"] == path
    if needs_auth and not is_login_path:
        if login:
            login_slug = op_slug(login["path"], login["method"])
            emit_block(lines, "And", [
                f'I use test data "{login_slug}_happy_path"',
                f'I send a "{login["method"].upper()}" request to "{login["path"]}"',
                f'I store the response field "{login["token_field"]}" as "access_token"',
            ])
        else:
            lines.append("    # TODO: endpoint requires auth but no login endpoint was found; provide a token via env/config.")

    if first_path_param(path):
        create = detect_create(spec, path, cfg)
        if create:
            create_slug = op_slug(create["collection_path"], "post")
            emit_block(lines, "And", [
                f'I use test data "{create_slug}_happy_path"',
                f'I send a "POST" request to "{create["collection_path"]}"',
                f'I store the response field "{create["id_field"]}" as "{create["param_name"]}"',
            ])
        else:
            param = first_path_param(path)
            lines.append(f"    # TODO: no create endpoint found for {{{param}}}; establish {{{param}}} in scenarioContext manually.")

    lines.append("")
    return lines


def operation_block(spec, path, method, operation, cfg, login, auth_hdr, auth_invalid):
    name = op_slug(path, method)
    summary = operation.get("summary") or f"{method.upper()} {path}"
    METHOD = method.upper()

    body_props = request_props(spec, operation)
    has_body = request_schema(spec, operation) is not None
    qparams = params_in(operation, "query")
    succ = success_status(operation)
    resp_schema = response_object_schema(spec, operation)
    req_fields = required_field_assertions(spec, resp_schema)
    stores = happy_store_steps(spec, path, method, resp_schema, login)

    lines: list[str] = []
    testdata: dict[str, dict] = {}

    # ── Happy path ────────────────────────────────────────────────────────────
    happy_key = f"{name}_happy_path"
    lines.append(f"  @{happy_key}")
    lines.append(f"  Scenario Outline: Happy Path — {summary} returns <expected_status>")
    if has_body:
        emit_block(lines, "Given", ['I use test data "<data_key>"'])
    when_path = path + ("?" + "&".join(f"{p['name']}=<{p['name']}>" for p in qparams) if qparams else "")
    add_step(lines, f'    When I send a "{METHOD}" request to "{when_path}"')
    thens = ["the response status should be <expected_status>"]
    if has_body:
        thens.append("the response body should match expected values from test data")
    thens += [f'the response field "{f}" should be a valid UUID' for f, k in req_fields if k == "uuid"]
    thens += [f'the response field "{f}" should not be empty' for f, k in req_fields if k == "string"]
    emit_block(lines, "Then", thens)
    for fld, ctx in stores:
        add_step(lines, f'    And I store the response field "{fld}" as "{ctx}"')
    lines.append("")
    cols = (["data_key"] if has_body else []) + [p["name"] for p in qparams] + ["expected_status"]
    row = ([happy_key] if has_body else []) + ["" for _ in qparams] + [succ]
    lines.append("    Examples:")
    lines.extend(format_table(cols, [row]))
    lines.append("")
    if has_body:
        testdata[happy_key] = make_testdata(body_props, None)

    # ── Negative paths ────────────────────────────────────────────────────────
    for gtag, header_step, col, default_val, codes in negative_groups(operation, cfg, auth_hdr, auth_invalid):
        scen_tag = f"{name}_negative_{gtag}"
        lines.append(f"  @{scen_tag}")
        lines.append(f"  Scenario Outline: Negative Path ({gtag}) — {summary} returns <expected_status>")
        if first_path_param(path) and "404" in codes:
            lines.append("    # TODO: 404 rows need a non-existent {id}; the Background creates a real resource.")
        n_givens = ([header_step] if header_step else []) + (['I use test data "<data_key>"'] if has_body else [])
        emit_block(lines, "Given", n_givens)
        add_step(lines, f'    When I send a "{METHOD}" request to "{path}"')
        emit_block(lines, "Then", ["the response status should be <expected_status>"])
        lines.append("")
        n_cols = (["data_key"] if has_body else []) + ([col] if col else []) + ["expected_status"]
        n_rows = []
        for code in codes:
            dk = f"{name}_{REASON.get(code, 'error_' + code)}"
            n_rows.append(([dk] if has_body else []) + ([default_val] if col else []) + [code])
            if has_body:
                testdata[dk] = make_testdata(body_props, code)
        lines.append("    Examples:")
        lines.extend(format_table(n_cols, n_rows))
        lines.append("")

    return lines, testdata


def build_feature_file(spec, path, path_item, cfg, login, auth_hdr, auth_invalid, global_security):
    name = path_slug(path)
    tag = resource_tag(path)
    methods = [(m, o) for m, o in path_item.items() if m.lower() in HTTP_METHODS]

    lines = [f"@api @{tag}", f"Feature: {path}"]
    for m, o in methods:
        lines.append(f"  {m.upper()} — {o.get('summary', '')}".rstrip())
    lines.append("")
    lines.extend(build_background(spec, path, path_item, cfg, login, global_security))

    testdata: dict[str, dict] = {}
    for m, o in methods:
        blk, td = operation_block(spec, path, m.lower(), o, cfg, login, auth_hdr, auth_invalid)
        lines.extend(blk)
        testdata.update(td)

    return name, "\n".join(lines).rstrip() + "\n", testdata


# ── Main ───────────────────────────────────────────────────────────────────────

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--spec", default=str(REPO_ROOT / "enrollment-api-final.json"),
                    help="Path to the OpenAPI JSON spec.")
    ap.add_argument("--config", default=None,
                    help="Optional JSON sidecar overriding inference (auth/forbidden/resources).")
    ap.add_argument("--out", default=None, help="Output root for --mode drafts (default: bdd_suite/drafts).")
    ap.add_argument("--mode", choices=["drafts", "atomic-skip", "atomic-overwrite"], default="drafts",
                    help="drafts: write under bdd_suite/drafts (default). "
                         "atomic-skip/atomic-overwrite: write into live features/api/atomic + testdata.")
    args = ap.parse_args(argv)

    spec_path = Path(args.spec)
    if not spec_path.exists():
        print(f"ERROR: spec not found: {spec_path}", file=sys.stderr)
        return 1
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8")) if args.config else {}

    if args.mode == "drafts":
        out_root = Path(args.out) if args.out else (BDD_SUITE / "drafts")
        features_dir = out_root / "features" / "atomic"
        testdata_dir = out_root / "testdata"
    else:
        features_dir = BDD_SUITE / "features" / "api" / "atomic"
        testdata_dir = DEMO_DIR / "testdata"
    skip_existing = args.mode == "atomic-skip"

    features_dir.mkdir(parents=True, exist_ok=True)
    testdata_dir.mkdir(parents=True, exist_ok=True)

    login = detect_login(spec, cfg)
    auth_hdr, auth_invalid = auth_perturbation(spec, cfg)
    global_security = spec.get("security")

    written_features, written_td, skipped = [], [], []
    for path, item in spec.get("paths", {}).items():
        if not any(m.lower() in HTTP_METHODS for m in item):
            continue
        name, content, testdata = build_feature_file(
            spec, path, item, cfg, login, auth_hdr, auth_invalid, global_security)

        fpath = features_dir / f"{name}.feature"
        if fpath.exists() and skip_existing:
            skipped.append(fpath)
        else:
            fpath.write_text(content, encoding="utf-8")
            written_features.append(fpath)

        if testdata:
            tdpath = testdata_dir / f"{name}.json"
            if tdpath.exists() and skip_existing:
                skipped.append(tdpath)
            else:
                tdpath.write_text(json.dumps(testdata, indent=2) + "\n", encoding="utf-8")
                written_td.append(tdpath)

    print(f"Mode: {args.mode}")
    print(f"Spec: {spec_path}")
    print(f"Config: {args.config or '(none — pure inference)'}")
    if login:
        print(f"Login endpoint: {login['method'].upper()} {login['path']} (token: {login['token_field']})")
    else:
        print("Login endpoint: (none detected)")
    print(f"Auth header (401): {auth_hdr}")
    print(f"Features dir: {features_dir}")
    print(f"Testdata dir: {testdata_dir}")
    print(f"\nFeature files written ({len(written_features)}):")
    for p in written_features:
        print(f"  + {p.name}")
    print(f"\nTestdata files written ({len(written_td)}):")
    for p in written_td:
        print(f"  + {p.name}")
    if skipped:
        print(f"\nSkipped existing ({len(skipped)}):")
        for p in skipped:
            print(f"  = {p.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
