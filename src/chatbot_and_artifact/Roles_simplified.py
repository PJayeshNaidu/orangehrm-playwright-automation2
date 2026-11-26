import os
import json
import time
from typing import List, Dict, Any, Optional
from datetime import datetime
from collections import defaultdict
import numpy as np
import re

from dotenv import load_dotenv
import lancedb
import pyarrow as pa

# LanceDB configuration for endpoint embeddings
# LANCEDB_PATH = "C:/qa-coverage-ai/mss-qe-scripts-generator-workflow/testapp/functional/lancedb_store"
ENDPOINT_EMBED_COLLECTION = "endpoint_role_embeddings"
ROLE_EMBED_COLLECTION = "endpoint_role_embeddings"

# LLM and Embedding imports commented out
from src.chatbot_and_artifact.AzureEmbeddingModel import AzureEmbeddingModel
from src.chatbot_and_artifact.AzureLLMModel import AzureLLMModel

load_dotenv()


class RolesExtractor:
    """Extracts and manages user roles from endpoints file.

    Simplified version: generates all_roles data from endpoints.
    LLM and embedding usage commented out.
    """

    def __init__(
        self,
        endpoints_file: str = "",
        output_dir: str = "roles_output",
        force: bool = False,
        max_prompt_tokens: int = 7000,
        lance_db_path: str = "C:/qa-coverage-ai/mss-qe-scripts-generator-workflow/testapp/functional/lancedb_store",
        all_role_details_path: str = "all_role_details.json",
        all_role_details_text_path: str = "all_role_details.txt",
    ):
        """Initialize the RolesExtractor.

        Args:
            endpoints_file: Path to endpoints JSON file.
            pages_file: Path to pages JSON file (commented out usage).
            output_dir: Directory to save extracted roles.
            force: Force regeneration even if outputs exist.
            max_prompt_tokens: Max tokens allowed for prompts.
        """
        self.endpoints_file = endpoints_file
        self.output_dir = output_dir
        self.force = force
        self.max_prompt_tokens = max_prompt_tokens
        self.lance_db_path = lance_db_path
        # LLM and Embedding initialization
        self.azure_embedding = AzureEmbeddingModel()
        self.azure_llm = AzureLLMModel()
        # Optional prompt/template paths (prefer repo-level prompts/inspect)
        repo_prompts_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), 'prompts'))
        default_roles_prompt = os.path.join(repo_prompts_dir, 'roles.prompt')
        default_roles_template = os.path.join(repo_prompts_dir, 'roles.template')
        # Fallback to module-local paths if repo prompts not present
        module_prompt = os.path.join(os.path.dirname(__file__), 'prompts','roles_prompt_capabilities.txt')
        module_template = os.path.join(os.path.dirname(__file__), 'prompts', 'roles_template.txt')

        self.roles_prompt_path = default_roles_prompt if os.path.exists(default_roles_prompt) else module_prompt
        self.roles_template_path = default_roles_template if os.path.exists(default_roles_template) else module_template

        # Create output directory
        os.makedirs(self.output_dir, exist_ok=True)

        # Paths for all_role_details files
        self.all_roles_json_path = all_role_details_path
        # Text version used by _get_role_chunks
        self.all_roles_txt_path = all_role_details_text_path

        # Load or generate role details
        self._initialize_role_details(force)

    def _initialize_role_details(self, force: bool = False):
        """Initialize or load all_role_details from endpoint file only (no pages mapping)."""
        if (not force) and os.path.exists(self.all_roles_json_path):
            print("Loading existing all_role_details files...")
            with open(self.all_roles_json_path, "r", encoding="utf-8") as f:
                self.all_roles_data = json.load(f)
            print(f"Loaded {len(self.all_roles_data)} roles from existing files")
            # If the human-readable text file was removed, regenerate it from JSON
            if not os.path.exists(self.all_roles_txt_path):
                try:
                    with open(self.all_roles_txt_path, "w", encoding="utf-8") as tf:
                        for role_id, role in sorted(self.all_roles_data.items()):
                            tf.write(f"Role Name: {role.get('role_name', role_id)}\n")
                            tf.write("Endpoints Accessible:\n")
                            for ep in role.get('endpoints_accessible', []):
                                tf.write(f"- {ep}\n")
                            tf.write("Source Files:\n")
                            for sf in role.get('source_files', []):
                                tf.write(f"- {sf}\n")
                            tf.write("\n" + ("-" * 80) + "\n\n")
                    print(f"Regenerated text summary: {self.all_roles_txt_path}")
                except Exception:
                    print(f"Warning: could not regenerate text file {self.all_roles_txt_path}")

            # If responsibilities already exist in the loaded JSON, mark them as generated
            try:
                self.responsibilities_generated = all(
                    bool(self.all_roles_data.get(r, {}).get('responsibilities'))
                    for r in self.all_roles_data
                )
            except Exception:
                self.responsibilities_generated = False

            # Ensure endpoint embeddings are available (load/create as needed)
            try:
                self._ensure_endpoint_embeddings(force)
            except Exception as e:
                print(f"Warning: failed to ensure endpoint embeddings: {e}")
            return

        print("Generating all_role_details from endpoint file...")

        with open(self.endpoints_file, "r", encoding="utf-8") as f:
            endpoints_data = json.load(f)

        endpoints_list = endpoints_data.get("endpoints", [])

        # Build role data structure (endpoints only, no pages mapping)
        roles_dict: Dict[str, Dict[str, Any]] = defaultdict(
            lambda: {
                "role_name": "",
                "endpoints_accessible": [],
                "source_files": set(),
            }
        )

        for endpoint in endpoints_list:
            method = endpoint.get("method", "")
            route = endpoint.get("route", "")
            required_roles = endpoint.get("required_roles", [])
            source_files = endpoint.get("source_files", [])

            endpoint_str = f"{method} {route}".strip()

            for role in required_roles:
                if not role:
                    continue
                if not roles_dict[role]["role_name"]:
                    roles_dict[role]["role_name"] = role

                if endpoint_str and endpoint_str not in roles_dict[role]["endpoints_accessible"]:
                    roles_dict[role]["endpoints_accessible"].append(endpoint_str)

                roles_dict[role]["source_files"].update(source_files)

        # Convert to regular dict and clean up
        self.all_roles_data = {}
        for role_name, role_data in roles_dict.items():
            self.all_roles_data[role_name] = {
                "role_name": role_data["role_name"],
                "endpoints_accessible": sorted(role_data["endpoints_accessible"]),
                "source_files": sorted(list(role_data["source_files"])),
                # responsibilities will be populated later via single LLM calls
                "responsibilities": ""
            }

        # Save JSON file
        with open(self.all_roles_json_path, "w", encoding="utf-8") as f:
            json.dump(self.all_roles_data, f, indent=2, ensure_ascii=False)

        # Also save a human-readable text file for chunking/searching
        try:
            with open(self.all_roles_txt_path, "w", encoding="utf-8") as tf:
                for role_id, role in sorted(self.all_roles_data.items()):
                    tf.write(f"Role Name: {role.get('role_name', role_id)}\n")
                    tf.write("Endpoints Accessible:\n")
                    for ep in role.get('endpoints_accessible', []):
                        tf.write(f"- {ep}\n")
                    tf.write("Source Files:\n")
                    for sf in role.get('source_files', []):
                        tf.write(f"- {sf}\n")
                    tf.write("\n" + ("-" * 80) + "\n\n")
        except Exception:
            print(f"Warning: could not write text file {self.all_roles_txt_path}")

        print(f"Generated all_role_details with {len(self.all_roles_data)} roles")
        print(f"Saved to: {self.all_roles_json_path} and {self.all_roles_txt_path}")
        # Defer responsibilities generation until `run()` to allow control over
        # API retry/delay parameters and avoid large LLM calls during init.
        self.responsibilities_generated = False

    # Feature search and LLM processing commented out
    # def get_feature_role_capabilities(self, feature_name: str) -> str:
    #     """Feature search commented out."""
    #     pass

    def _get_role_chunks(self, role_names: List[str]) -> List[str]:
        """Get text chunks for each role from the generated text file."""
        with open(self.all_roles_txt_path, "r", encoding="utf-8") as f:
            full_text = f.read()

        lines = full_text.split("\n")
        role_chunks = []
        current_role = None
        current_chunk: List[str] = []

        for line in lines:
            if line.startswith("Role Name:"):
                if current_role and current_chunk:
                    role_chunks.append("\n".join(current_chunk))
                current_role = line.replace("Role Name:", "").strip()
                current_chunk = [line]
            elif line.startswith("-" * 80):
                if current_role and current_chunk:
                    role_chunks.append("\n".join(current_chunk))
                current_role = None
                current_chunk = []
            elif current_role:
                current_chunk.append(line)

        if current_role and current_chunk:
            role_chunks.append("\n".join(current_chunk))

        filtered_chunks = []
        for chunk in role_chunks:
            for role_name in role_names:
                if f"Role Name: {role_name}" in chunk:
                    filtered_chunks.append(chunk)
                    break

        return filtered_chunks

    def _get_role_with_feature(self, feature_name: str, top_k: int = 5) -> List[str]:
        """Get roles that have access to a given feature (endpoint).

        Uses the top-k most similar endpoints (by cosine similarity) and
        returns the distinct roles associated with those endpoints.
        """
        # Embed feature once (with retries)
        try:
            feature_embedding = self._embed_text_with_retries(feature_name)
        except Exception as e:
            print(f"Warning: embedding feature failed: {e}")
            return []
        try:
            if hasattr(self, 'endpoint_vectors') and len(self.endpoint_vectors) > 0:
                # Normalize vectors for cosine similarity
                feat_vec = np.array(feature_embedding, dtype=float)
                feat_norm = np.linalg.norm(feat_vec)
                if feat_norm == 0:
                    return []
                feat_vec = feat_vec / feat_norm

                # endpoint_vectors stored as numpy array (N x D)
                ev = self.endpoint_vectors
                # Normalize endpoint vectors
                ev_norms = np.linalg.norm(ev, axis=1)
                # Avoid division by zero
                ev_norms[ev_norms == 0] = 1.0
                ev_normalized = ev / ev_norms[:, None]

                # Compute cosine similarities
                sims = ev_normalized.dot(feat_vec)

                # If top_k <= 0, nothing to return
                if top_k <= 0:
                    return []

                # Order endpoints by descending similarity
                order = np.argsort(-sims)

                # Collect unique roles in the order of highest-matching endpoints
                roles_collected: List[str] = []
                seen_roles = set()

                for idx in order:
                    # iterate roles for this endpoint in stored order
                    for r in self.endpoint_roles[idx]:
                        if r and r not in seen_roles:
                            seen_roles.add(r)
                            roles_collected.append(r)
                            if len(roles_collected) >= top_k:
                                break
                    if len(roles_collected) >= top_k:
                        break
                return roles_collected
        except Exception as e:
            print(f"Lookup failed: {e}")
            return []

    # ==================== Roles -> LLM formatting ====================
    def _load_file_if_exists(self, path: str) -> str:
        try:
            if path and os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    return f.read()
        except Exception:
            pass
        return ""

    def _set_api_retry(self, api_delay: int = 3, max_retries: int = 3):
        self._api_delay = api_delay
        self._max_retries = max_retries
        # Note: do not set a global pre-call delay here. The pre-call delay
        # will be applied only during responsibilities generation to avoid
        # unnecessary waits for other LLM calls.

    def _llm_call_with_retries(self, messages, max_tokens=7000, temperature=0.7):
        max_retries = getattr(self, '_max_retries', 3)
        api_delay = getattr(self, '_api_delay', 3)
        last_err = None
        # Optionally wait before the first call to reduce immediate rate limiting
        pre_delay = getattr(self, '_pre_call_delay', 0)
        if pre_delay and pre_delay > 0:
            try:
                print(f"Waiting {pre_delay}s before LLM call to avoid immediate rate limits...")
                time.sleep(pre_delay)
            except Exception:
                pass

        for attempt in range(1, max_retries + 1):
            try:
                return self.azure_llm.create_completion(messages=messages, max_tokens=max_tokens, temperature=temperature)
            except Exception as e:
                last_err = e
                if attempt == max_retries:
                    break
                # If provider suggests a specific retry-after interval, honor it.
                wait = None
                try:
                    msg = str(e)
                    m = re.search(r'retry after\s*(\d+)', msg, re.IGNORECASE)
                    if m:
                        wait = int(m.group(1))
                except Exception:
                    wait = None

                if wait is None:
                    # fallback to exponential backoff based on api_delay
                    wait = api_delay * (2 ** (attempt - 1))

                print(f"LLM call failed (attempt {attempt}/{max_retries}): {e}. Retrying in {wait}s...")
                time.sleep(wait)
        return f"ERROR: LLM call failed after {max_retries} attempts: {last_err}"

    def _embed_text_with_retries(self, text: str):
        max_retries = getattr(self, '_max_retries', 3)
        api_delay = getattr(self, '_api_delay', 3)
        last_err = None
        for attempt in range(1, max_retries + 1):
            try:
                return self.azure_embedding.embed_text(text)
            except Exception as e:
                last_err = e
                if attempt == max_retries:
                    break
                wait = api_delay * (2 ** (attempt - 1))
                print(f"Embedding call failed (attempt {attempt}/{max_retries}): {e}. Retrying in {wait}s...")
                time.sleep(wait)
        raise RuntimeError(f"Embedding failed after {max_retries} attempts: {last_err}")

    def _embed_texts_with_retries(self, texts: List[str]):
        max_retries = getattr(self, '_max_retries', 3)
        api_delay = getattr(self, '_api_delay', 3)
        last_err = None
        for attempt in range(1, max_retries + 1):
            try:
                return self.azure_embedding.embed_texts(texts)
            except Exception as e:
                last_err = e
                if attempt == max_retries:
                    break
                wait = api_delay * (2 ** (attempt - 1))
                print(f"Batch embedding failed (attempt {attempt}/{max_retries}): {e}. Retrying in {wait}s...")
                time.sleep(wait)
        # Fallback: try per-item
        results = []
        for t in texts:
            results.append(self._embed_text_with_retries(t))
        return results

    def _chunk_list(self, items: List[Any], size: int) -> List[List[Any]]:
        if not items:
            return []
        return [items[i:i+size] for i in range(0, len(items), size)]
    def generate_responsibilities_for_all_roles(self, max_tokens: int = 7000, temperature: float = 0.7, force: bool = False, chunk_size: int = 20, per_chunk_delay: int = 30) -> None:
        """Generate responsibilities for each role using a single LLM call per role.

        This will populate `self.all_roles_data[role]['responsibilities']` and
        save the updated JSON. After generation it will ensure endpoint and
        role embeddings exist in LanceDB.
        """
        prompt_tpl = self._load_file_if_exists(self.roles_prompt_path)

        for role, rdata in self.all_roles_data.items():
            if rdata.get('responsibilities') and not force:
                # skip existing unless forced
                continue

            endpoints = rdata.get('endpoints_accessible', [])
            # chunk endpoints and request responsibilities per-chunk
            endpoint_chunks = self._chunk_list(endpoints, chunk_size)
            chunk_responses: List[str] = []

            system_prompt = prompt_tpl or ""
            if system_prompt:
                try:
                    system_prompt = system_prompt.format(feature_name="", role_details="", related_pages="")
                except Exception:
                    pass

            for ci, chunk in enumerate(endpoint_chunks, start=1):
                endpoints_text = "\n".join([f"- {e}" for e in chunk])
                user_msg = (
                    f"Create a concise list of responsibilities for role '{role}' based ONLY on the following endpoints (chunk {ci}/{len(endpoint_chunks)}):\n\n"
                    f"{endpoints_text}\n\n"
                    "Return responsibilities as short bullet points."
                )

                messages = []
                if system_prompt:
                    messages.append({"role": "system", "content": system_prompt})
                messages.append({"role": "user", "content": user_msg})

                # send one chunk request and collect the text response
                resp_chunk = self._llm_call_with_retries(messages, max_tokens=max_tokens, temperature=temperature)
                chunk_responses.append(resp_chunk)

                # sleep between chunk requests to avoid rate limits (pre-call delay is applied only before first call)
                if ci < len(endpoint_chunks):
                    try:
                        time.sleep(per_chunk_delay)
                    except Exception:
                        pass

            # combine chunk responses into final responsibilities text
            resp_text = "\n\n".join([r for r in chunk_responses if r])
            self.all_roles_data[role]['responsibilities'] = resp_text

        # Persist updated roles JSON
        try:
            with open(self.all_roles_json_path, 'w', encoding='utf-8') as jf:
                json.dump(self.all_roles_data, jf, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Warning: could not save updated roles JSON: {e}")

        # Ensure embeddings for endpoints and roles are created
        try:
            self._ensure_endpoint_embeddings(force)
        except Exception as e:
            print(f"Warning: failed to ensure endpoint embeddings: {e}")

        try:
            self._ensure_role_embeddings(force)
        except Exception as e:
            print(f"Warning: failed to ensure role embeddings: {e}")

    # def _ensure_role_embeddings(self, force: bool = False):
    #     """Create or load role responsibility embeddings into LanceDB.

    #     Table columns: role_name, responsibilities, vector
    #     """
    #     # Build role -> responsibilities mapping
    #     roles = list(self.all_roles_data.keys())
    #     role_texts = [f"{r}: {self.all_roles_data[r].get('responsibilities','')}" for r in roles]

    #     db = lancedb.connect(self.lance_db_path)

    #     # If table exists and not force, load and return
    #     if ROLE_EMBED_COLLECTION in db.table_names() and not force:
    #         table = db.open_table(ROLE_EMBED_COLLECTION)
    #         rows = table.to_pandas()
    #         self.role_texts = rows['role_name'].tolist()
    #         self.role_vectors = np.vstack([np.array(v, dtype=float) for v in rows['vector'].tolist()])
    #         print(f"✅ Loaded {len(self.role_texts)} role embeddings from LanceDB (no rebuild).")
    #         return

    #     # Generate embeddings for role_texts
    #     DIM = None
    #     vectors = []
    #     batch_size = 64
    #     for i in range(0, len(role_texts), batch_size):
    #         batch = role_texts[i:i+batch_size]
    #         batch_embeddings = self._embed_texts_with_retries(batch)

    #         for be in batch_embeddings:
    #             arr = np.array(be, dtype=np.float32)
    #             vectors.append(arr)
    #             if DIM is None:
    #                 DIM = arr.shape[0]

    #     if DIM is None:
    #         raise RuntimeError("Failed to generate role embeddings")

    #     schema = pa.schema([
    #         pa.field('role_name', pa.string()),
    #         pa.field('responsibilities', pa.string()),
    #         pa.field('vector', pa.list_(pa.float32(), DIM))
    #     ])

    #     if ROLE_EMBED_COLLECTION in db.table_names():
    #         if force:
    #             db.drop_table(ROLE_EMBED_COLLECTION)

    #     table = db.create_table(ROLE_EMBED_COLLECTION, schema=schema)

    #     data = []
    #     for idx, r in enumerate(roles):
    #         data.append({
    #             'role_name': r,
    #             'responsibilities': self.all_roles_data[r].get('responsibilities',''),
    #             'vector': vectors[idx].tolist()
    #         })

    #     table.add(data)

    #     rows = table.to_pandas()
    #     self.role_texts = rows['role_name'].tolist()
    #     self.role_vectors = np.vstack([np.array(v, dtype=float) for v in rows['vector'].tolist()])

    #     print(f"✅ Role embeddings created and stored: {len(self.role_texts)} items (dim={DIM})")

    def fetch_roles_for_feature(self, feature_name: str, top_k: int = 5) -> Dict[str, Any]:
        """Find endpoints matching feature using top-k endpoints, then return roles with only those endpoints and responsibilities.

        Returns a dict with keys: matched_endpoints, role_map (role->{endpoints,responsibilities}), groups (roleset->endpoints)
        """
        result: Dict[str, Any] = {
            'matched_endpoints': [],
            'role_map': {},
            'groups': {}
        }

        # Embed feature and find matching endpoints
        try:
            feat_emb = self._embed_text_with_retries(feature_name)
        except Exception as e:
            print(f"Warning: embedding feature failed: {e}")
            return result
        feat_vec = np.array(feat_emb, dtype=float)
        feat_norm = np.linalg.norm(feat_vec)
        if feat_norm == 0 or not hasattr(self, 'endpoint_vectors'):
            return result
        feat_vec = feat_vec / feat_norm

        ev = self.endpoint_vectors
        ev_norms = np.linalg.norm(ev, axis=1)
        ev_norms[ev_norms == 0] = 1.0
        ev_norm = ev / ev_norms[:, None]
        sims = ev_norm.dot(feat_vec)

        # Select endpoints ordered by similarity but limit to top_k unique roles
        if top_k <= 0:
            return result

        order = np.argsort(-sims)

        selected_roles: List[str] = []
        seen_roles = set()
        used_idxs: List[int] = []

        # Walk endpoints in similarity order, collect unique roles until we have top_k
        for idx in order:
            used_idxs.append(int(idx))
            for r in self.endpoint_roles[idx]:
                if r and r not in seen_roles:
                    seen_roles.add(r)
                    selected_roles.append(r)
                    if len(selected_roles) >= top_k:
                        break
            if len(selected_roles) >= top_k:
                break

        # Build matched_endpoints as endpoints that contributed to selected roles (preserve order)
        matched_endpoints = []
        role_map: Dict[str, List[str]] = {}
        for idx in used_idxs:
            ep = self.endpoint_texts[idx]
            included = False
            for r in self.endpoint_roles[idx]:
                if r in selected_roles:
                    role_map.setdefault(r, []).append(ep)
                    included = True
            if included:
                matched_endpoints.append(ep)

        # Build role_map with responsibilities (limit to selected roles, preserve selected_roles order)
        role_info: Dict[str, Dict[str, Any]] = {}
        for r in selected_roles:
            eps = role_map.get(r, [])
            role_info[r] = {
                'endpoints': sorted(list(dict.fromkeys(eps))),
                'responsibilities': self.all_roles_data.get(r, {}).get('responsibilities', '')
            }

        # Group endpoints by their exact role sets (co-occurrence) restricted to used_idxs
        groups: Dict[str, List[str]] = {}
        for idx in used_idxs:
            roles_for_ep = tuple(sorted(self.endpoint_roles[idx]))
            groups.setdefault(str(roles_for_ep), []).append(self.endpoint_texts[idx])

        result['matched_endpoints'] = matched_endpoints
        result['role_map'] = role_info
        result['groups'] = groups
        result['selected_roles'] = selected_roles
        return result

    def generate_final_feature_output(self, feature_name: str, top_k: int = 5, max_tokens: int = 7000, temperature: float = 0.7) -> Dict[str, Any]:
        """Generate the final formatted capabilities document for a feature.

        Uses prompt/template files and a single LLM call.
        """
        data = self.fetch_roles_for_feature(feature_name, top_k)
        prompt_tpl = self._load_file_if_exists(self.roles_prompt_path)
        template_tpl = self._load_file_if_exists(self.roles_template_path)

        # Build a concise role_details section
        role_blocks = []
        for role, info in data.get('role_map', {}).items():
            block = [f"Role Name: {role}", "Endpoints Accessible:"]
            for e in info.get('endpoints', []):
                block.append(f"- {e}")
            block.append("Responsibilities:")
            for line in (info.get('responsibilities') or '').splitlines():
                if line.strip():
                    block.append(line)
            role_blocks.append("\n".join(block))

        combined_role_details = "\n\n".join(role_blocks)

        if template_tpl:
            user_msg = (
                f"Please format the following feature capabilities according to the template:\n\nTemplate:\n{template_tpl}\n\n"
                f"Feature: {feature_name}\n\nRole Details:\n{combined_role_details}\n\nRelated Pages: """
            )
        else:
            user_msg = (
                f"Produce a formatted capabilities document for feature '{feature_name}':\n\nRole Details:\n{combined_role_details}\n"
            )

        messages = []
        if prompt_tpl:
            try:
                sys_prompt = prompt_tpl.format(feature_name=feature_name, role_details=combined_role_details, related_pages="")
                print(sys_prompt)
            except Exception:
                sys_prompt = prompt_tpl
            messages.append({"role": "system", "content": sys_prompt})
        messages.append({"role": "user", "content": user_msg})

        # with open("C:/qa-coverage-ai/mss-qe-scripts-generator-workflow/src/chatbot_and_artifact/debug_messages.txt", "w", encoding="utf-8") as debug_f:
        #     for message in messages:
        #         debug_f.write(f"Role: {message['role']}\n")
        #         debug_f.write(f"Content:\n{message['content']}\n")
        #         debug_f.write("\n" + ("=" * 80) + "\n\n")


        final_text = self._llm_call_with_retries(messages, max_tokens=max_tokens, temperature=temperature)

        # Save final output
        # timestamp = time.strftime("%Y%m%d-%H%M%S")
        # safe_feature = feature_name.lower().replace(' ', '_')[:80]
        # final_filename = f"{safe_feature}_feature_capabilities_{timestamp}.md"
        # final_path = os.path.join(self.output_dir, final_filename)
        # try:
        #     with open(final_path, 'w', encoding='utf-8') as ff:
        #         ff.write(final_text)
        # except Exception:
        #     final_path = None

        return {"response": final_text, 
                #"saved_path": final_path, 
                "meta": data}

    def _ensure_endpoint_embeddings(self, force: bool = False):
        """Create or load endpoint embeddings into LanceDB and into-memory arrays.

        This will build a table `ENDPOINT_EMBED_COLLECTION` under `LANCEDB_PATH` containing
        unique endpoint texts, their roles, and vectors. Also loads `self.endpoint_vectors`,
        `self.endpoint_texts`, and `self.endpoint_roles` for fast in-memory similarity.
        """
        # Build unique endpoint -> roles mapping
        endpoint_map = {}
        for role_name, role_data in self.all_roles_data.items():
            for endpoint in role_data.get('endpoints_accessible', []):
                if not endpoint:
                    continue
                endpoint_map.setdefault(endpoint, set()).add(role_name)

        endpoints = list(endpoint_map.keys())

        # Connect to LanceDB path
        db = lancedb.connect(self.lance_db_path)

        # If table exists and force is False, load from it and return
        if ENDPOINT_EMBED_COLLECTION in db.table_names() and not force:
            table = db.open_table(ENDPOINT_EMBED_COLLECTION)
            rows = table.to_pandas()
            self.endpoint_texts = rows['endpoint_text'].tolist()
            self.endpoint_roles = rows['roles'].tolist()
            self.endpoint_vectors = np.vstack([np.array(v, dtype=float) for v in rows['vector'].tolist()])
            print(f"✅ Loaded {len(self.endpoint_texts)} endpoint embeddings from LanceDB (no rebuild).")
            return

        # Else, we need to (re)generate embeddings and create the table
        DIM = None
        vectors = []
        print(f"🔹 Generating embeddings for {len(endpoints)} unique endpoints...")
        batch_size = 64
        for i in range(0, len(endpoints), batch_size):
            batch = endpoints[i:i+batch_size]
            batch_embeddings = self._embed_texts_with_retries(batch)

            # Ensure numpy arrays
            for be in batch_embeddings:
                arr = np.array(be, dtype=np.float32)
                vectors.append(arr)
                if DIM is None:
                    DIM = arr.shape[0]

        if DIM is None:
            raise RuntimeError("Failed to generate endpoint embeddings")

        # Save into LanceDB table (recreate if force)
        schema = pa.schema([
            pa.field('endpoint_text', pa.string()),
            pa.field('roles', pa.list_(pa.string())),
            pa.field('vector', pa.list_(pa.float32(), DIM))
        ])

        if ENDPOINT_EMBED_COLLECTION in db.table_names():
            if force:
                db.drop_table(ENDPOINT_EMBED_COLLECTION)

        table = db.create_table(ENDPOINT_EMBED_COLLECTION, schema=schema)

        # Build data and add
        data = []
        for idx, ep in enumerate(endpoints):
            data.append({
                'endpoint_text': ep,
                'roles': sorted(list(endpoint_map[ep])),
                'vector': vectors[idx].tolist()
            })

        table.add(data)

        # Load into memory for fast similarity operations
        rows = table.to_pandas()
        self.endpoint_texts = rows['endpoint_text'].tolist()
        self.endpoint_roles = rows['roles'].tolist()
        self.endpoint_vectors = np.vstack([np.array(v, dtype=float) for v in rows['vector'].tolist()])

        print(f"✅ Endpoint embeddings created and stored: {len(self.endpoint_texts)} items (dim={DIM})")

    def run(self,feature_name: str, top_k: int = 5, api_delay: int = 3, max_retries: int = 3):
        # self._initialize_role_details()
        # configure retry/backoff behavior for LLM and embedding calls
        self._set_api_retry(api_delay=api_delay, max_retries=max_retries)
        # generate responsibilities if not already done
        if not getattr(self, 'responsibilities_generated', False):
            try:
                # enable a pre-call delay before each LLM request during
                # responsibilities generation to reduce immediate rate-limit errors
                self._pre_call_delay = api_delay
                self.generate_responsibilities_for_all_roles()
                # clear the pre-call delay so other LLM calls are immediate
                self._pre_call_delay = 0
                self.responsibilities_generated = True
            except Exception as e:
                print(f"Warning: responsibilities generation failed: {e}")
        role_names = self._get_role_with_feature(feature_name, top_k)
        role_chunks = self._get_role_chunks(role_names)
        # Save the output chunks to a timestamped text file for easy inspection
        # timestamp = time.strftime("%Y%m%d-%H%M%S")
        # safe_feature = feature_name.lower().replace(' ', '_')[:80]
        # out_filename = f"{safe_feature}_roles_{timestamp}.txt"
        # out_path = os.path.join(self.output_dir, out_filename)

        # try:
        #     with open(out_path, 'w', encoding='utf-8') as out_f:
        #         out_f.write(f"Feature: {feature_name}\n")
        #         if not role_chunks:
        #             out_f.write("No matching roles found.\n")
        #         else:
        #             for i, chunk in enumerate(role_chunks, start=1):
        #                 out_f.write(f"--- ROLE CHUNK {i} ---\n")
        #                 out_f.write(chunk)
        #                 out_f.write("\n\n")
        #     print(f"Saved role chunks to: {out_path}")
        # except Exception as e:
        #     print(f"Warning: failed to write role chunks to file: {e}")

        # Generate final formatted capabilities using roles/responsibilities
        try:
            final = self.generate_final_feature_output(feature_name, top_k=top_k)
            #final_outfile = final.get('saved_path')
            final_response = final.get('response')
            final_meta = final.get('meta')
        except Exception as e:
            print(f"Warning: final feature formatting failed: {e}")
            final_response = None
            #final_outfile = None
            final_meta = None

        return {
            'role_chunks_raw': role_chunks,
            #'role_chunks_path': out_path if os.path.exists(out_path) else None,
            'final_response': final_response,
            #'final_saved_path': final_outfile,
            'final_meta': final_meta
        }

if __name__ == "__main__":
    endpoints_file = os.getenv("ENDPOINTS_FILE", "endpoints_details.json")
    
    extractor = RolesExtractor(
        endpoints_file=endpoints_file,
        force=False,
    )



    result = extractor.run("Create Investor Profile",0.6,3,5)
    print(result['final_response'])
