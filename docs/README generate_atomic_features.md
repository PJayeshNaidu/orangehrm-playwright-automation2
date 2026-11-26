# Atomic Feature Generator

`generate_atomic_features.py` turns an **OpenAPI spec** into **BDD feature files + testdata skeletons**
that match our atomic test format — one feature file per endpoint, wired up with a chained
`Background`, happy + negative scenarios, and per-endpoint testdata.

It is **application-agnostic**: it has no hardcoded knowledge of the enrollment API. Everything it
needs (which endpoint logs you in, how a resource is created, which header drives a 403, which fields
to assert) is **derived from the spec**, so the same script works on any OpenAPI 3.0 / 3.1 document.

- **Input:** an OpenAPI JSON spec.
- **Output:** `<endpoint>.feature` files + `<endpoint>.json` testdata, ready to review and fill in.
- **Dependencies:** none — Python 3 standard library only.
- **Depends only on generic steps:** every line it emits already exists in
  `bdd_suite/steps/api/generic_api.steps.ts` (plus the single app step
  `Given the API is available at base URL`). It never invents a step — a built-in whitelist makes it
  fail loudly if it ever tries to.

---

## Quick start

Run from the repo root:

```bash
# Generate into the safe drafts/ folder (nothing existing is overwritten)
python API_Testing/demo_gainwell/src/generate_atomic_features.py --spec enrollment-api-final.json
```

Output lands in:

```
API_Testing/demo_gainwell/bdd_suite/drafts/features/atomic/*.feature
API_Testing/demo_gainwell/bdd_suite/drafts/testdata/*.json
```

Review the drafts, fill in real testdata values, then move the files you want into the live
`bdd_suite/features/api/atomic/` and `testdata/` folders.

### Options

| Flag | Default | Purpose |
|------|---------|---------|
| `--spec` | `enrollment-api-final.json` | Path to the OpenAPI JSON spec. |
| `--config` | *(none)* | Optional JSON sidecar that overrides the auto-detection (see [Tuning](#tuning-for-other-apis-optional-config)). |
| `--out` | `bdd_suite/drafts` | Output root (only used in `drafts` mode). |
| `--mode` | `drafts` | `drafts` = write to `drafts/`. `atomic-skip` = write into the live `features/api/atomic` + `testdata`, **never** overwriting an existing file. `atomic-overwrite` = write into the live tree, overwriting. |

The console prints what it detected (login endpoint, auth header) and every file it wrote — a quick
sanity check before you look at the output.

---

## What it generates

**One feature file per endpoint path** (all HTTP methods on that path share a file), plus **one
testdata file per endpoint** keyed by tag. For `POST /v1/enrollments`:

```gherkin
@api @enrollment
Feature: /v1/enrollments
  POST — Save Draft enrollment
  GET — List enrollments by status

  Background:
    Given the API is available at base URL
    And I use test data "v1_auth_login_post_happy_path"
    And I send a "POST" request to "/v1/auth/login"
    And I store the response field "access_token" as "access_token"

  @v1_enrollments_post_happy_path
  Scenario Outline: Happy Path — Save Draft enrollment returns <expected_status>
    Given I use test data "<data_key>"
    When I send a "POST" request to "/v1/enrollments"
    Then the response status should be <expected_status>
    And the response body should match expected values from test data
    And the response field "application_id" should be a valid UUID
    And the response field "tracking_number" should not be empty
    And I store the response field "application_id" as "id"

    Examples:
      | data_key                       | expected_status |
      | v1_enrollments_post_happy_path | 200             |

  @v1_enrollments_post_negative_tenant   # 403 — bad x-tenant-id
  @v1_enrollments_post_negative_auth     # 401 — bad Authorization
  @v1_enrollments_post_negative_payload  # 400 / 409 — bad body
  ...
```

### Naming (so a filename maps back to the endpoint)

- **File / testdata name** = the path (version kept, `{id}` → `by_id`): `/v1/enrollments/{id}/submit`
  → `v1_enrollments_by_id_submit.feature` + `v1_enrollments_by_id_submit.json`.
- **Scenario tag / data key** = `<path>_<method>_<variant>`: `v1_enrollments_post_happy_path`,
  `v1_enrollments_post_forbidden`, etc. Sorted in a folder, all endpoints for a resource cluster together.

---

## How it works — OpenAPI → Gherkin

The generator walks the spec's `paths`. For each operation it applies these mapping rules:

| From the OpenAPI spec | Becomes in the feature |
|---|---|
| `summary` | The scenario title text + `Feature:` description line |
| HTTP method + path | `When I send a "<METHOD>" request to "<path>"` |
| `requestBody` present | `Given I use test data "<data_key>"` + a testdata skeleton from the request schema |
| first documented `2xx` | the happy-path `expected_status` |
| success response `required` fields | `should be a valid UUID` (uuid fields) / `should not be empty` (plain strings) |
| query parameters | added to the path + an `Examples` column (`?status=<status>`) |
| documented `4xx/5xx` | negative scenarios (see below) |

### The chained Background (the important part)

Instead of a domain-specific "an enrollment is started" step, setup is a **chain of generic steps** in
the `Background`, and the generator figures the chain out from the spec:

1. **Auth** — if the endpoint requires auth (the spec's `security`) and isn't the login endpoint itself,
   it finds the **login endpoint** (the operation whose success response contains a token-like field such
   as `access_token`) and emits:
   ```gherkin
   And I use test data "<login>_happy_path"
   And I send a "POST" request to "<login_path>"
   And I store the response field "<token_field>" as "access_token"
   ```
   Storing something as `access_token` makes the step library auto-attach it as the `Bearer` token on
   every following request — that's how all later calls are authenticated.

2. **Resource creation** — if the path has a `{id}`-style parameter, it finds the **create endpoint**
   (the `POST` on the parent collection), calls it, and stores the new id under the parameter name:
   ```gherkin
   And I use test data "<create>_happy_path"
   And I send a "POST" request to "<collection_path>"
   And I store the response field "<uuid_field>" as "id"
   ```
   Now `{id}` in the scenario paths resolves to a real, freshly-created resource.

Because `Background` runs before every scenario, each scenario gets a fresh login + resource
automatically.

### Negative scenarios

Documented error codes are grouped by *what makes them fail*, each as its own `Scenario Outline`:

- **`_negative_auth` (401)** — overrides the auth header (`Authorization`, derived from the spec's
  `securitySchemes`) with an invalid value.
- **`_negative_tenant` (403)** — overrides a non-auth header the operation declares (e.g. `x-tenant-id`)
  with an invalid value. The group is named after that header, so on another API it might be
  `_negative_store` for an `X-Store-Id` header.
- **`_negative_payload` (400/404/409/…)** — no header change; the bad request body / missing resource
  drives the failure.

Each negative row gets its own `data_key` and a testdata skeleton.

### Testdata files

One JSON file per endpoint, keyed by data_key. The step library resolves a key by looking it up across
all files, so a `Background` can reference the login endpoint's data even though it lives in a different
file.

```json
{
  "v1_enrollments_post_happy_path":  { "request": { "provider_name": "", "email_address": "" }, "expected_response": {} },
  "v1_enrollments_post_forbidden":   { "request": { "provider_name": "" }, "expected_response": { "status": 403 } }
}
```

`request` is a **schema-derived skeleton** (correct field names, empty values). You fill in realistic
values. `expected_response` is `{}` for happy paths (fill in what you want to assert) and the HTTP code
for negatives.

---

## Tuning for other APIs (optional `--config`)

Auto-detection is best-effort. When it guesses wrong on an unusual spec, pass a small JSON sidecar with
`--config` — every key is optional and overrides just that guess:

```json
{
  "auth": {
    "login_op": "POST /v1/auth/login",
    "token_field": "access_token",
    "header_401": "Authorization",
    "invalid_token": "invalid-token"
  },
  "forbidden": {
    "header_403": "x-tenant-id",
    "invalid_value": "UNKNOWN-TENANT-99"
  },
  "resources": {
    "{id}": { "create_op": "POST /v1/enrollments", "id_field": "application_id" }
  }
}
```

```bash
python API_Testing/demo_gainwell/src/generate_atomic_features.py \
    --spec my-other-api.json --config my-config.json
```

**Proof it's application-agnostic:** run it against a completely different spec (e.g. a pet store API)
with no config and it correctly discovers *that* API's login endpoint, token field, create endpoint,
path-parameter name, and 403 header — producing the same shape of output with none of the enrollment
names.

---

## What you still do by hand

The generator produces a **correct skeleton**, not a finished suite. After generating you:

- Fill testdata `request` values with realistic data, and `expected_response` with what you want asserted.
- Add extra happy-path variants (the generator seeds one row per endpoint; add more `Examples` rows +
  matching testdata keys for edge cases like "special characters", "missing field", etc.).
- Resolve any `# TODO` comments it leaves — e.g. a `404` row needs a *non-existent* id even though the
  `Background` creates a real one; or an endpoint needs auth but no login endpoint was found.
- Trim assertions if you want fewer than the required-field set it emits.

---

## Under the hood (for reference)

- **No new step definitions required.** The generated features use only the generic steps in
  `bdd_suite/steps/api/generic_api.steps.ts` and the one bootstrap step in `app_specific.steps.ts`.
- The generator validates every step line it writes against an internal whitelist of those steps and
  errors out rather than emit anything unsupported.
- It handles both OpenAPI **3.0** (`nullable`) and **3.1** (union `type: ["null","string"]`) schemas.
- Safe by default: `drafts` mode never touches hand-tuned files; `atomic-skip` won't overwrite.

## Troubleshooting

| Symptom | Likely cause / fix |
|---|---|
| Background has a `# TODO: no login endpoint` | No operation returns a token-like field. Add `auth.login_op` + `auth.token_field` to a `--config`. |
| Background has a `# TODO: no create endpoint for {id}` | No `POST` on the parent collection path. Add `resources."{id}".create_op` + `id_field` to a `--config`. |
| 403 scenario missing / folded into `_negative_payload` | The operation declares no non-auth header to perturb. Add `forbidden.header_403` to a `--config`. |
| `I use test data "X"` fails at runtime | The key doesn't exist in any testdata file — check the data_key spelling against the `.json`. |
