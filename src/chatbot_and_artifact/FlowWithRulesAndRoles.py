"""
FlowWithRulesAndRoles: Generates comprehensive application flows combining rules, roles, and functionality analysis.

This module integrates:
1. RolesExtractor - Identifies roles with access to features
2. RulesExtractor - Retrieves business rules related to features
3. CodeFunctionalityAnalyzer - Analyzes application functionality
4. Creates generalized flows and role-specific mermaid diagrams

Usage:
    flow_generator = FlowWithRulesAndRoles(
        roles_endpoints_file="endpoints_details.json",
        rules_json_path="business_rules_output/all_business_rules.json",
        output_dir="flow_output",
        similarity_threshold=0.4
    )
    
    result = flow_generator.run(
        feature_query="User authentication workflow",
        similarity_threshold=0.5
    )
"""

import os
import json
import time
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import numpy as np

from dotenv import load_dotenv
import logging
import sys
import argparse

from src.chatbot_and_artifact.AzureLLMModel import AzureLLMModel
from src.chatbot_and_artifact.StopwordRemover import PromptCompressor

load_dotenv()

class FlowWithRulesAndRoles:
    """
    Generates comprehensive application flows by combining roles, business rules,
    and functionality analysis to create both generalized flows and role-specific diagrams.
    """

    def __init__(
            self,
            roles_endpoints_file: str = "endpoints_details.json",
            rules_json_path: str = "business_rules_output/all_business_rules.json",
            # Paths to precomputed files (no extractors will be run). These
            # are REQUIRED by the pipeline at runtime — no fallback will be used.
            roles_file_path: Optional[str] = None,
            rules_file_path: Optional[str] = None,
            functionality_file_path: Optional[str] = None,
            output_dir: str = "flow_output",
            collection_name: str = "functional_doc_embeddings",
            lancedb_path: str = "./lancedb_store",
            similarity_threshold: float = 0.4,
            max_retry_attempts: int = 3,
            retry_delay: int = 5,
            api_call_delay: int = 2,
            top_k: int = 15,
            max_tokens_general: int = 10000,
                max_tokens_role: int = 15000,
                # Optional path to a prompt template file. If provided this file
                # will be loaded and used as the prompt template for generating
                # flows/mermaids. If not provided, the class will attempt to load
                # `prompts/app_flow_prompt.txt` relative to this module.
                prompt_file: Optional[str] = None
    ):
        """
        Initialize FlowWithRulesAndRoles.

        Args:
            roles_endpoints_file: Path to endpoints JSON file for role extraction
            rules_json_path: Path to business rules JSON file
            output_dir: Directory to save generated flows
            collection_name: LanceDB collection name for functional docs
            lancedb_path: Path to LanceDB storage
            similarity_threshold: Threshold for role/rule matching (0.0-1.0)
            max_retry_attempts: Max retry attempts for LLM calls
            retry_delay: Delay between retries in seconds
            api_call_delay: Delay after successful API calls
            top_k: Number of top results to retrieve
        """
        # self.roles_endpoints_file = roles_endpoints_file
        # self.rules_json_path = rules_json_path
        # Precomputed files (must be provided to run pipeline)
        self.roles_file_path = roles_file_path
        self.rules_file_path = rules_file_path
        self.functionality_file_path = functionality_file_path
        self.output_dir = output_dir
        self.collection_name = collection_name
        self.lancedb_path = lancedb_path
        self.similarity_threshold = similarity_threshold
        self.max_retry_attempts = max_retry_attempts
        self.retry_delay = retry_delay
        self.api_call_delay = api_call_delay
        self.top_k = top_k
        # Max token limits for LLM calls (generalized flow and per-role)
        self.max_tokens_general = max_tokens_general
        self.max_tokens_role = max_tokens_role
        
        # Events data (to be loaded from JSON)
        self.events_data = None

        # Create output directory
        os.makedirs(self.output_dir, exist_ok=True)

        # No extractor or analyzer initialization. This class expects the
        # caller to provide precomputed `roles`, `rules` and `functionality`
        # via files (see `roles_file_path`, `rules_file_path`,
        # `functionality_file_path`). Do NOT provide any fallback.
        print("Initializing Flow Generator components (file-based)...")
        self.llm_model = AzureLLMModel()
        
        # Initialize prompt compressor for large role prompts
        self.prompt_compressor = PromptCompressor()

        # Load pages file path from environment (if provided)
        self.pages_file_path = os.getenv("PAGES_FILE", "")
        self.pages_data = self._load_pages_file(self.pages_file_path)
        # Prompt template loading: prefer explicit `prompt_file`, then env var,
        # then the repo-level `prompts/inspect/app_flow.prompt` if present,
        # then a fallback file inside the module `prompts` folder.
        repo_prompt = os.path.abspath(os.path.join(os.path.dirname(__file__), 'prompts', 'app_flow.prompt'))
        module_prompt = os.path.join(os.path.dirname(__file__), 'prompts', 'app_flow_prompt.txt')
        self.prompt_file_path = prompt_file or os.getenv('APP_FLOW_PROMPT_FILE') or (repo_prompt if os.path.exists(repo_prompt) else module_prompt)
        self.app_flow_prompt = None
        try:
            if self.prompt_file_path and os.path.exists(self.prompt_file_path):
                with open(self.prompt_file_path, 'r', encoding='utf-8') as pf:
                    self.app_flow_prompt = pf.read()
        except Exception:
            # If prompt can't be loaded, leave it as None and fallback to
            # existing inline strict instructions in the methods.
            self.app_flow_prompt = None

        print(" Components initialized successfully!")

    # ==================== Role Extraction ====================

    def get_roles_for_feature(self, feature_query: str) -> Dict[str, Any]:
        """
        Extract roles that have access to a given feature using similarity matching.

        Args:
            feature_query: Feature name or description

        Returns:
            Dictionary with role information and endpoints
        """
        # Load roles from a precomputed file. No fallbacks; file must be provided.
        print(f"\n{'='*70}")
        print(f"🔍 Loading Roles from file for: {feature_query}")
        print(f"{'='*70}")

        if not self.roles_file_path:
            raise Exception("roles_file_path not provided to FlowWithRulesAndRoles")

        if not os.path.exists(self.roles_file_path):
            raise Exception(f"roles file not found: {self.roles_file_path}")

        try:
            with open(self.roles_file_path, 'r', encoding='utf-8') as f:
                text = f.read()

            # Try plain JSON first
            try:
                data = json.loads(text)
            except Exception:
                data = None

            # If not plain JSON, attempt to extract a JSON code block from Markdown
            if data is None and isinstance(text, str):
                import re
                # match ```json { ... } ``` or ``` { ... } ``` blocks
                codeblock_re = re.compile(r'```(?:json)?\s*(\{[\s\S]*?\}|\[[\s\S]*?\])\s*```', re.IGNORECASE)
                m = codeblock_re.search(text)
                if m:
                    json_block = m.group(1)
                    try:
                        data = json.loads(json_block)
                    except Exception:
                        data = None

            # If still not JSON, try to parse simple line-based roles lists from markdown
            if data is None:
                lines = [l.rstrip() for l in text.splitlines()]
                roles_parsed = []

                # look for bullet lists of roles
                import re
                bullet_re = re.compile(r'^\s*[-*•]\s+(.*)')
                for line in lines:
                    m = bullet_re.match(line)
                    if m:
                        content = m.group(1).strip()
                        if content:
                            roles_parsed.append(content)

                # fallback: any non-empty line becomes a role
                if not roles_parsed:
                    compact = [l.strip() for l in lines if l.strip()]
                    roles_parsed = compact

                data = {"roles": roles_parsed}

            roles_list: List[str] = []
            roles_map: Dict[str, Any] = {}
            role_chunks: List[str] = []

            raw_roles = []
            if isinstance(data, dict):
                if 'roles' in data and isinstance(data['roles'], list):
                    raw_roles = data['roles']
                if 'roles_map' in data and isinstance(data['roles_map'], dict):
                    # seed roles_map from provided map
                    for k, v in data['roles_map'].items():
                        roles_map[k] = v
                if 'role_chunks' in data and isinstance(data['role_chunks'], list):
                    role_chunks = data['role_chunks']
            elif isinstance(data, list):
                raw_roles = data

            # Normalize raw_roles into simple role name list and a roles_map
            for entry in raw_roles:
                if isinstance(entry, dict):
                    # support several possible name keys
                    name = entry.get('role_name') or entry.get('name') or entry.get('role')
                    if not name:
                        # try to infer single-key dict
                        if len(entry) == 1:
                            name = next(iter(entry.keys()))
                    if name:
                        if name not in roles_list:
                            roles_list.append(name)
                        # store the full entry for later use
                        roles_map[name] = entry
                        try:
                            role_chunks.append(json.dumps(entry, ensure_ascii=False))
                        except Exception:
                            role_chunks.append(str(entry))
                elif isinstance(entry, str):
                    if entry and entry not in roles_list:
                        roles_list.append(entry)

            if not roles_list:
                raise Exception("No roles found in roles file")

            print(f"✓ Loaded {len(roles_list)} roles: {roles_list}")

            return {
                "query": feature_query,
                "roles": roles_list,
                "role_chunks": role_chunks,
                "roles_map": roles_map,
                "similarity_threshold": self.similarity_threshold
            }
        except Exception as e:
            raise

    # ==================== Rules Extraction ====================

    def get_rules_for_feature(self, feature_query: str) -> Dict[str, Any]:
        """
        Extract business rules related to a feature.

        Args:
            feature_query: Feature name or description

        Returns:
            Dictionary with business rules
        """
        # Load business rules from a precomputed file. No fallbacks; file must be provided.
        print(f"\n{'='*70}")
        print(f"📋 Loading Business Rules from file for: {feature_query}")
        print(f"{'='*70}")

        if not self.rules_file_path:
            raise Exception("rules_file_path not provided to FlowWithRulesAndRoles")

        if not os.path.exists(self.rules_file_path):
            raise Exception(f"rules file not found: {self.rules_file_path}")

        try:
            with open(self.rules_file_path, 'r', encoding='utf-8') as f:
                text = f.read()

                # Try JSON first
                try:
                    data = json.loads(text)
                except Exception:
                    data = None

            # If not JSON, attempt to parse structured Markdown
            if data is None:
                import re
                lines = text.splitlines()

                # We expect rule blocks under headings (## or ###) where each block
                # contains bullet key-value lines like:
                # - **Rule ID:** PREAPPROVAL_REQUIRED
                # - **Description:** ...
                # - **Validation Logic:** ...
                # - **Impact on User Experience:** ...

                heading_re = re.compile(r'^(#{2,6})\s*(.+)')
                kv_re = re.compile(r'^\s*[-*]\s*\*\*(?P<key>[^*]+)\*\*:\s*(?P<val>.*)', re.IGNORECASE)

                rules_parsed: List[Dict[str, str]] = []
                current: Optional[Dict[str, str]] = None

                for raw in lines:
                    line = raw.rstrip()
                    h = heading_re.match(line)
                    if h:
                        # start a new rule block
                        if current:
                            rules_parsed.append(current)
                        current = {
                            "title": h.group(2).strip(),
                            "rule_id": None,
                            "description": "",
                            "validation_logic": "",
                            "impact": ""
                        }
                        continue

                    if current is None:
                        # attempt to find standalone kv groups (no heading)
                        m = kv_re.match(line)
                        if m:
                            key = m.group('key').strip().lower()
                            val = m.group('val').strip()
                            # start a new rule when encountering Rule ID
                            if 'rule id' in key and not current:
                                current = {"title": None, "rule_id": val, "description": "", "validation_logic": "", "impact": ""}
                            else:
                                # ignore stray kv until we have a current block
                                pass
                        else:
                            # skip until we find a heading or kv
                            pass
                        continue

                    # inside a current block
                    m = kv_re.match(line)
                    if m:
                        key = m.group('key').strip().lower()
                        val = m.group('val').strip()
                        if 'rule id' in key:
                            current['rule_id'] = val
                        elif 'description' in key:
                            current['description'] = val
                        elif 'validation' in key:
                            current['validation_logic'] = val
                        elif 'impact' in key or 'user experience' in key:
                            current['impact'] = val
                        else:
                            # fallback append to description
                            if current.get('description'):
                                current['description'] += ' ' + val
                            else:
                                current['description'] = val
                    else:
                        # non-kv lines inside a block are appended to description
                        if line.strip():
                            if current.get('description'):
                                current['description'] += ' ' + line.strip()
                            else:
                                current['description'] = line.strip()

                # append last block
                if current:
                    rules_parsed.append(current)

                # As a last resort, if we found no heading blocks, try to extract
                # any bullet-based rule items (simple list of - Rule: desc)
                if not rules_parsed:
                    bullet_re = re.compile(r'^\s*[-*]\s+(.*)')
                    tmp = []
                    for line in lines:
                        m = bullet_re.match(line)
                        if m:
                            content = m.group(1).strip()
                            if ':' in content:
                                name, desc = content.split(':', 1)
                                tmp.append({"title": name.strip(), "description": desc.strip(), "rule_id": None, "validation_logic": "", "impact": ""})
                            else:
                                tmp.append({"title": content, "description": "", "rule_id": None, "validation_logic": "", "impact": ""})
                    rules_parsed = tmp

                data = {"rules": rules_parsed}

            # Normalize into rules_summary with expected keys
            rules_summary: List[Dict[str, Any]] = []
            if isinstance(data, dict) and 'rules' in data and isinstance(data['rules'], list):
                for rule in data['rules']:
                    if isinstance(rule, dict):
                        title = rule.get('title') or rule.get('name') or rule.get('heading')
                        rule_id = rule.get('rule_id') or rule.get('id') or None
                        description = rule.get('description') or ''
                        validation = rule.get('validation_logic') or rule.get('validation') or ''
                        impact = rule.get('impact') or rule.get('impact_on_user_experience') or rule.get('user_impact') or ''

                        # if no rule_id, try to infer from title by uppercasing and underscoring
                        if not rule_id and title:
                            rule_id = ''.join(c if c.isalnum() else '_' for c in title).upper()

                        rules_summary.append({
                            "rule_id": rule_id,
                            "name": title,
                            "description": description.strip(),
                            "validation_logic": validation.strip(),
                            "impact": impact.strip()
                        })
            elif isinstance(data, list):
                for rule in data:
                    if isinstance(rule, dict):
                        title = rule.get('title') or rule.get('name')
                        rules_summary.append({
                            "rule_id": rule.get('rule_id') or None,
                            "name": title,
                            "description": rule.get('description') or '',
                            "validation_logic": rule.get('validation_logic') or '',
                            "impact": rule.get('impact') or ''
                        })

            if not rules_summary:
                raise Exception("No business rules found in rules file")

            print(f"✓ Loaded {len(rules_summary)} business rules")

            return {
                "query": feature_query,
                "rules": rules_summary,
                "rules_count": len(rules_summary)
            }
        except Exception as e:
            raise

    # ==================== Functionality Analysis ====================

    def get_functionality_analysis(self, feature_query: str) -> Optional[str]:
        """
        Analyze application functionality for a feature using modular query approach.

        Args:
            feature_query: Feature name or description

        Returns:
            Analysis text or None if failed
        """
        print(f"\n{'='*70}")
        print(f"🔬 Loading Functionality Analysis from file for: {feature_query}")
        print(f"{'='*70}")

        if not self.functionality_file_path:
            raise Exception("functionality_file_path not provided to FlowWithRulesAndRoles")

        if not os.path.exists(self.functionality_file_path):
            raise Exception(f"functionality file not found: {self.functionality_file_path}")

        try:
            with open(self.functionality_file_path, 'r', encoding='utf-8') as f:
                try:
                    data = json.load(f)
                    # support both {'analysis': '...'} and plain string
                    if isinstance(data, dict) and 'analysis' in data:
                        return data['analysis']
                    # if it's a dict with other keys, convert to formatted json text
                    return json.dumps(data, indent=2)
                except Exception:
                    # plain text
                    return f.read()
        except Exception as e:
            raise

    def _load_pages_file(self, filepath: str) -> Any:
        """Load pages file from given filepath (JSON) if exists."""
        if not filepath:
            return None
        try:
            if os.path.exists(filepath):
                with open(filepath, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                print(f"Pages file not found at: {filepath}")
                return None
        except Exception as e:
            print(f"Error loading pages file: {e}")
            return None

    # ==================== Flow Generation ====================

    # NOTE: the previous `generate_generalized_flow` method was removed —
    # generation of a combined mermaid now happens via role-specific
    # diagrams + `generate_combined_mermaid`. If an explicit generalized
    # flow/mermaid is needed prior to role generation, consider invoking
    # a dedicated LLM call using `self.app_flow_prompt`.

    def _parse_simple_and_mermaid(self, response: str) -> Tuple[str, str]:
        """Parse LLM response into (simple_flow, mermaid) using same logic as ApplicationFlowGenerator.parse_llm_response."""
        simple_flow = ''
        mermaid = ''

        lines = response.split('\n')
        current_section = None
        mermaid_lines = []
        simple_lines = []
        in_mermaid = False

        for line in lines:
            if '```mermaid' in line.lower():
                in_mermaid = True
                current_section = 'mermaid'
                continue
            elif '```' in line and in_mermaid:
                in_mermaid = False
                continue

            if 'simple' in line.lower() and 'flow' in line.lower():
                current_section = 'simple_flow'
                continue
            elif 'mermaid' in line.lower() and not in_mermaid:
                current_section = 'mermaid'
                continue

            if in_mermaid or current_section == 'mermaid':
                if line.strip() and not line.strip().startswith('#'):
                    mermaid_lines.append(line)
            elif current_section == 'simple_flow':
                if line.strip():
                    simple_lines.append(line.strip())

        simple_flow = '\n'.join(simple_lines) if simple_lines else 'Flow not generated'
        mermaid = '\n'.join(mermaid_lines) if mermaid_lines else 'flowchart TD\n    A[Start] --> B[End]'
        return simple_flow, mermaid


    def _normalize_and_validate_mermaid(self, mermaid_text: str, feature_query: Optional[str] = None) -> str:
        """
        Ensure the mermaid diagram is syntactically-correct and normalized.

        Strategy:
        1. Very light local normalization: trim whitespace, ensure a leading 'flowchart TD' header
        2. Apply a lightweight sanity check: ensure arrows and nodes look OK
        3. If heuristic checks fail or the diagram looks complex, ask the LLM to "clean and output ONLY a valid mermaid code block".

        Returns a mermaid string (without surrounding triple backticks).
        """
        if not mermaid_text:
            return 'flowchart TD\n    A[Start] --> B[End]'

        mt = mermaid_text.strip()

        # If the block includes ```, strip code fences and comments
        if mt.startswith('```'):
            # remove fences
            mt = '\n'.join([ln for ln in mt.splitlines() if not ln.strip().startswith('```')])

        # Basic normalize: ensure a flowchart header
        if not mt.lower().lstrip().startswith('flowchart'):
            mt = 'flowchart TD\n' + mt

        # Quick heuristics for validity
        lines = [l.rstrip() for l in mt.splitlines() if l.strip()]

        # If there are at least one arrow or subgraph, assume likely valid
        arrows_found = any(('-->' in l or '->' in l or 'subgraph' in l.lower()) for l in lines)
        if arrows_found and len(lines) > 1:
            # try small fixes: ensure consistent arrow format and tidy spacing
            cleaned_lines = [lines[0]]  # keep header
            for l in lines[1:]:
                ln = l.strip()
                # normalize common arrow variants
                ln = ln.replace('—>', '-->')  # em-dash variants
                ln = ln.replace('–>', '-->')
                # ensure node labels are bracketed similarly
                cleaned_lines.append(ln)

            mt = '\n'.join(cleaned_lines)
            return mt

        # Otherwise we fallback to asking LLM to clean the mermaid similarly to eraser.io's output
        # try:
        #     instruction = (
        #         "You are a mermaid diagram formatter.\n"
        #         "Given an input mermaid diagram (which may contain syntax issues), return ONLY a single valid mermaid diagram code block (no commentary) that is syntactically correct and compatible with Mermaid's flowchart TD format.\n"
        #         "Preserve the logical steps and merge nodes sensibly. If there are authority lines or placeholders, make them proper node definitions. Return only the mermaid code block (triple backticks surrounding the mermaid content are acceptable)."
        #     )

        #     prompt = instruction + "\n\nInput mermaid:\n" + mt
        #     # Use a small token request to format
        #     response = self.llm_model.create_completion(
        #         messages=[{"role": "user", "content": prompt}],
        #         max_tokens=1024,
        #         temperature=0.9
        #     )

        #     if response:
        #         # _parse_simple_and_mermaid will extract mermaid section if present
        #         _, cleaned = self._parse_simple_and_mermaid(response)
        #         cleaned = cleaned.strip()
        #         if cleaned:
        #             # ensure header
        #             if not cleaned.lower().startswith('flowchart'):
        #                 cleaned = 'flowchart TD\n' + cleaned
        #             return cleaned

        # except Exception:
        #     pass

        # Ultimate fallback — return a minimal flowchart wrapper
        # return 'flowchart TD\n    A[Start] --> B[End]'


    # NOTE: removed helper methods that derived a simple flow string from
    # mermaid diagrams. If simple-flow extraction is required in future, add
    # a small, focused helper or reintroduce the prior implementation.



    # ==================== Mermaid Diagram Generation ====================

    def generate_role_specific_diagram(
            self,
            feature_query: str,
            role_name: str,
            rules_data: Dict[str, Any],
            functionality_analysis: Optional[str],
            role_chunk: Optional[str] = None,
            events: Optional[List[Dict[str, Any]]] = None
            , prompt_template: Optional[str] = None
        ) -> Tuple[str, str]:
        """
        Generate a detailed mermaid diagram for a specific role's workflow.

        Args:
            feature_query: The feature query
            role_name: The role for which to generate the diagram
            rules_data: Business rules information
            functionality_analysis: Functionality analysis text
            role_chunk: Optional role-specific context chunk
            events: Optional list of event dictionaries from the application flow

        Returns:
            Mermaid diagram syntax as string
        """
        print(f"\n  🔷 Generating diagram for role: {role_name}")

        rules_text = ""
        if rules_data.get("rules"):
            rules_text = "\n".join([
                f"- {rule.get('name', 'N/A')}: {rule.get('description', 'N/A')}"
                for rule in rules_data["rules"]
            ])
        else:
            rules_text = "No specific business rules"

        functionality_context = functionality_analysis if functionality_analysis else "No detailed analysis"

        # Determine prompt template: explicit parameter -> loaded prompt -> fallback
        fallback_instruction = """
You must return ONLY the following with NO additional text:

```mermaid
[Your mermaid flowchart code here]
```
Create a mermaid flow that demonstrates the manner in which the specific role would interact
as per the current feature. If the role has no interactions with the feature return a statement
indicating the same.

"""

        prompt_template_to_use = prompt_template or self.app_flow_prompt or fallback_instruction
        try:
            if '{feature_name' in prompt_template_to_use:
                prompt_header = prompt_template_to_use.format(feature_name=feature_query)
            else:
                prompt_header = prompt_template_to_use
        except Exception:
            prompt_header = prompt_template_to_use

        pages_section = "No pages file available"
        if self.pages_data:
            try:
                pages_section = json.dumps(self.pages_data, indent=2)
            except Exception:
                pages_section = str(self.pages_data)

        role_details_section = ""
        if role_chunk:
            role_details_section = f"\nRole Details:\n{role_chunk}\n"

        events_section = ""
        if events:
            events_summary = "\n".join([
                f"- Step {evt.get('step', 'N/A')}: {evt.get('type', 'N/A')} at {evt.get('url', 'N/A')}"
                for evt in events[:10]  # Include first 10 events for context
            ])
            events_section = f"\nApplication Events Context:\n{events_summary}\n"

        prompt = f"""{prompt_header}

    Feature: {feature_query}
    Role: {role_name}

    Pages and Endpoints Data:
    {pages_section} these are the pages available in the application
    {role_details_section} these are the endpoints accessible to this role
    {events_section} this is the feature specific navigation of urls
    Business Rules:
    {rules_text}

    Functionality Context:
    {functionality_context}
    """

        # Check prompt size and compress if necessary
        prompt_length = len(prompt)
        if prompt_length > self.max_tokens_role * 4:  # Approx 4 chars per token
            print(f"    ⚠️  Prompt size large ({prompt_length:,} chars), compressing...")
            prompt = self.prompt_compressor.compress(
                prompt,
                target_tokens=self.max_tokens_role,
                aggressive=True
            )

        try:
            time.sleep(self.api_call_delay)
            response = self.llm_model.create_completion(
                messages=[{"role": "user", "content": prompt}],
                max_tokens=self.max_tokens_role,
                temperature=0.7
            )

            if response:
                simple_flow_role, mermaid_role = self._parse_simple_and_mermaid(response)
                print(f"    ✓ Diagram generated for {role_name}")
                return mermaid_role, simple_flow_role
            else:
                raise Exception(f"LLM returned empty response for role {role_name}")
        except Exception as e:
            raise Exception(f"Error generating diagram for {role_name}: {e}")



    def generate_all_role_diagrams(
            self,
            feature_query: str,
            roles: List[str],
            rules_data: Dict[str, Any],
            functionality_analysis: Optional[str],
            roles_map: Optional[Dict[str, str]] = None,
            events: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, str]:
        """
        Generate mermaid diagrams for all roles.

        Args:
            feature_query: The feature query
            roles: List of role names
            rules_data: Business rules information
            functionality_analysis: Functionality analysis text
            roles_map: Optional mapping of role_name -> role chunk text
            events: Optional list of event dictionaries from the application flow

        Returns:
            Dictionary mapping role names to diagrams
        """
        print(f"\n  Generating role-specific diagrams for {len(roles)} roles...")
        diagrams = {}

        for role in roles:
            role_chunk = None
            if roles_map and isinstance(roles_map, dict):
                role_chunk = roles_map.get(role)

            mermaid_role, simple_flow_role = self.generate_role_specific_diagram(
                feature_query,
                role,
                rules_data,
                functionality_analysis,
                role_chunk=role_chunk,
                events=events
            )
            diagrams[role] = {
                "mermaid": mermaid_role,
                "simple_flow": simple_flow_role
            }

        print(f"  ✓ Generated {len(diagrams)} role-specific diagrams")
        return diagrams


    def combine_role_mermaids(
        self,
        feature_query: str,
        role_diagrams: Dict[str, Dict[str, str]]
    ) -> str:
        """
        Combine individual role mermaid diagrams by asking the LLM to merge
        them into a single, syntactically-correct mermaid diagram.

        Returns: combined_mermaid (string)
        """
        print(f"\n  🔗 Combining role mermaids into a single mermaid flow")

        # Collect mermaid blocks that appear to be real diagrams (not placeholders or text)
        mermaids = []
        for role, data in (role_diagrams or {}).items():
            mer = (data or {}).get('mermaid') or ''
            if not mer:
                continue

            # Quick heuristics to ignore 'no interactions' or very short/default diagrams
            mer_clean = mer.strip()
            if not mer_clean:
                continue
            # consider it an interaction if it contains 'flowchart' or '->' or '-->' or 'subgraph'
            if ('flowchart' in mer_clean.lower() or '->' in mer_clean or '-->' in mer_clean or 'subgraph' in mer_clean.lower()):
                mermaids.append({"role": role, "mermaid": mer_clean})

        if not mermaids:
            print("    ⚠️ No role mermaids with interactions found — returning placeholder flow")
            return 'flowchart TD\n    A[Start] --> B[End]'

        # Build context for the LLM merge and call a dedicated function that
        # performs ONLY the LLM call and returns the raw combined mermaid.
        role_mermaid_texts = []
        for item in mermaids:
            role_mermaid_texts.append(f"### Role: {item['role']}\n{item['mermaid']}")

        context = "\n\n".join(role_mermaid_texts)

        try:
            combined_mermaid = self.generate_combined_mermaid(feature_query, context)
            # Normalize and validate the combined mermaid to ensure correct syntax
            try:
                normalized = self._normalize_and_validate_mermaid(combined_mermaid, feature_query)
                print("    ✓ Combined mermaid created and normalized")
                return normalized
            except Exception:
                print("    ⚠️ Normalization failed or returned nothing; returning raw LLM output")
                return combined_mermaid
        except Exception as e:
            print(f"    ✗ Failed to combine mermaids via LLM: {e}")
            # Fallback: try a simple merge by stitching role diagrams as subgraphs
            merged_lines = ["flowchart TD"]
            for item in mermaids:
                mer_lines = [l for l in item['mermaid'].splitlines() if l.strip()]
                if mer_lines and mer_lines[0].lower().startswith('flowchart'):
                    mer_lines = mer_lines[1:]

                merged_lines.append(f"  subgraph {item['role']}")
                for ml in mer_lines:
                    merged_lines.append(f"    {ml}")
                merged_lines.append("  end")

            merged_text = "\n".join(merged_lines)
            # Fallback: return merged mermaid text
            return merged_text

    def generate_combined_mermaid(self, feature_query: str, per_role_context: str, prompt_template: Optional[str] = None) -> str:
        """
        Perform a dedicated LLM call to merge per-role mermaid diagrams into a single mermaid.

        Args:
            feature_query: Feature name for context in the prompt
            per_role_context: The joined per-role mermaid strings to include in the prompt

        Returns:
            A mermaid diagram string (may be unnormalized).
        """
        fallback_instruction = """
    CRITICAL OUTPUT REQUIREMENTS: Return ONLY two sections and nothing more.

    1) Simple Flow:
    Simple Flow:
    [Step] -> [Step] -> [Step]

    2) MERMAID DIAGRAM (single mermaid code block):
    ```mermaid
    [Your combined mermaid flowchart code here]
    ```

    Do NOT add any extra text, commentary, or headers.
    """

        prompt_template_to_use = prompt_template or self.app_flow_prompt or fallback_instruction
        try:
            if '{feature_name' in prompt_template_to_use:
                prompt_header = prompt_template_to_use.format(feature_name=feature_query)
            else:
                prompt_header = prompt_template_to_use
        except Exception:
            prompt_header = prompt_template_to_use

        prompt = f"""{prompt_header}

    Feature: {feature_query}

    Per-role mermaids:
    {per_role_context}

    If the per-role mermaid states that this particular role has no interactions with the feature,
    ignore that role's mermaid diagram when combining. The simple flow should represent the overall
    flow across all roles. It should not follow the mermaids step-by-step, but rather synthesize a coherent
    flow that captures the main steps and interactions. It reflect a high-level overview of how the feature operates
    across all roles.
    Return only the Simple Flow and the combined mermaid code block as specified above. The mermaid should be syntactically correct.
    """
        time.sleep(self.api_call_delay)

        response = self.llm_model.create_completion(
            messages=[{"role": "user", "content": prompt}],
            max_tokens=self.max_tokens_general,
            temperature=0.7
        )

        if not response:
            raise Exception("LLM returned empty response while combining role mermaids")

        # Parse and extract the mermaid section from the LLM response
        _, combined_mermaid = self._parse_simple_and_mermaid(response)
        return combined_mermaid

    # ==================== File Operations ====================

    def save_results(
            self,
            feature_query: str,
            generalized_flow: str,
            generalized_mermaid: str,
            role_diagrams: Dict[str, Dict[str, str]],
            roles_data: Dict[str, Any],
            rules_data: Dict[str, Any]
    ) -> Dict[str, str]:
        """
        Save all generated flows and diagrams to files.

        Args:
            feature_query: The feature query
            generalized_flow: Generalized flow text
            role_diagrams: Dictionary of role-specific diagrams
            roles_data: Roles information
            rules_data: Rules information

        Returns:
            Dictionary with paths to all saved files
        """
        print(f"\n{'='*70}")
        print(f"💾 Saving Results")
        print(f"{'='*70}")

        timestr = time.strftime("%Y%m%d-%H%M%S")
        safe_filename = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in feature_query)

        saved_files = {}

        # Save a single role-based mermaid file that contains simple flow and each role mermaid
        rolebased_path = os.path.join(self.output_dir, f"{safe_filename}_rolebased_mermaids_{timestr}.txt")
        with open(rolebased_path, 'w', encoding='utf-8') as f:
            # generalized_flow may be a simple flow string
            f.write(f"simple flow: {generalized_flow}\n")
            f.write("rolebased mermaid:\n")
            for role, data in role_diagrams.items():
                mer = data.get('mermaid', '')
                f.write(f"{role} {mer}\n")

        saved_files["rolebased_combined"] = rolebased_path
        print(f"✓ Saved role-based mermaids file: {rolebased_path}")

        # Create merged mermaid combining all role diagrams into a single mermaid using subgraphs
        merged_mermaid_lines = ["flowchart TD"]
        for role, data in role_diagrams.items():
            mer = data.get('mermaid', '')
            # Remove leading 'flowchart' line if present
            mer_lines = [l for l in mer.splitlines() if l.strip()]
            if mer_lines and mer_lines[0].lower().startswith('flowchart'):
                mer_lines = mer_lines[1:]

            # Wrap in subgraph
            merged_mermaid_lines.append(f"  subgraph {role}")
            for ml in mer_lines:
                merged_mermaid_lines.append(f"    {ml}")
            merged_mermaid_lines.append("  end")

        merged_mermaid = "\n".join(merged_mermaid_lines)
        merged_mermaid_path = os.path.join(self.output_dir, f"{safe_filename}_merged_mermaid_{timestr}.md")
        with open(merged_mermaid_path, 'w', encoding='utf-8') as f:
            f.write(f"# Merged Mermaid Diagram for {feature_query}\n\n```mermaid\n")
            f.write(merged_mermaid)
            f.write("\n```")

        saved_files["merged_mermaid"] = merged_mermaid_path
        print(f"✓ Saved merged mermaid: {merged_mermaid_path}")

        # Save the LLM-combined mermaid (if present) and the simple flow
        try:
            combined_mermaid_path = os.path.join(self.output_dir, f"{safe_filename}_combined_mermaid_{timestr}.md")
            with open(combined_mermaid_path, 'w', encoding='utf-8') as f:
                f.write(f"# Combined Mermaid Diagram for {feature_query}\n\n```mermaid\n")
                f.write(generalized_mermaid)
                f.write("\n```")

            saved_files["combined_mermaid"] = combined_mermaid_path
            print(f"✓ Saved LLM-combined mermaid: {combined_mermaid_path}")

            # Save simple flow text
            combined_simple_path = os.path.join(self.output_dir, f"{safe_filename}_combined_simple_flow_{timestr}.txt")
            with open(combined_simple_path, 'w', encoding='utf-8') as f:
                if isinstance(generalized_flow, str):
                    f.write(generalized_flow)
                else:
                    f.write(str(generalized_flow))

            saved_files["combined_simple_flow"] = combined_simple_path
            print(f"✓ Saved combined simple flow: {combined_simple_path}")
        except Exception as e:
            print(f"✗ Failed to save combined mermaid or simple flow: {e}")

        # Save comprehensive metadata
        metadata_path = os.path.join(
            self.output_dir,
            f"{safe_filename}_metadata_{timestr}.json"
        )
        metadata = {
            "feature_query": feature_query,
            "generated_at": datetime.now().isoformat(),
            "roles": roles_data.get("roles", []),
            "roles_count": len(roles_data.get("roles", [])),
            "business_rules_count": rules_data.get("rules_count", 0),
            "business_rules": rules_data.get("rules", []),
            "saved_files": saved_files,
            "combined_mermaid": generalized_mermaid,
            "combined_simple_flow": generalized_flow,
            "similarity_threshold": self.similarity_threshold
        }
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)

        saved_files["metadata"] = metadata_path
        print(f"✓ Saved metadata: {metadata_path}")

        return saved_files

    # ==================== Main Pipeline ====================

    def run(
            self,
            feature_query: str,
            similarity_threshold: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Execute the complete flow generation pipeline.

        Args:
            feature_query: Feature name or description
            similarity_threshold: Override default similarity threshold

        Returns:
            Dictionary with all generated flows, diagrams, and metadata
        """
        print(f"\n{'='*80}")
        print(f"🚀 Flow Generation Pipeline - Feature: {feature_query}")
        print(f"{'='*80}\n")

        start_time = time.time()

        # Update similarity threshold if provided
        if similarity_threshold:
            self.similarity_threshold = similarity_threshold

        try:
            # Step 1: Extract roles
            roles_data = self.get_roles_for_feature(feature_query)

            # Step 2: Extract rules
            rules_data = self.get_rules_for_feature(feature_query)

            # Step 3: Analyze functionality
            functionality_analysis = self.get_functionality_analysis(feature_query)

            # Step 4: (Previously generated a generalized flow via LLM.)
            # That functionality has been removed; use a placeholder here.
            generalized_flow = 'Flow not generated'
            generalized_mermaid = 'flowchart TD\n    A[Start] --> B[End]'

            # Step 5: Generate role-specific diagrams
            role_diagrams = {}
            if roles_data.get("roles"):
                role_diagrams = self.generate_all_role_diagrams(
                    feature_query,
                    roles_data["roles"],
                    rules_data,
                    functionality_analysis,
                    roles_map=roles_data.get('roles_map'),
                    events=getattr(self, 'events_data', None)
                )
            else:
                raise Exception("No roles identified for feature")

            # Step 5b: Combine role mermaids into a single mermaid using the LLM
            # Only include role mermaids that represent interactions; combine_role_mermaids
            # will filter out placeholders and non-interaction outputs.
            try:
                combined_mermaid = self.combine_role_mermaids(
                    feature_query,
                    role_diagrams
                )
                # override generalized outputs with the LLM-combined mermaid
                # (simple-flow derivation from mermaid was removed).
                generalized_mermaid = combined_mermaid
            except Exception as e:
                print(f"✗ Failed to combine role mermaids: {e}")
                # Keep previously generated generalized flow if combination fails

            # Step 6: Save results
            # saved_files = self.save_results(
            #     feature_query, generalized_flow, generalized_mermaid, role_diagrams, roles_data, rules_data
            # )

            elapsed_time = time.time() - start_time

            # Prepare final result
            result = {
                "status": "success",
                "feature_query": feature_query,
                "roles": roles_data.get("roles", []),
                "rules_count": rules_data.get("rules_count", 0),
                "generalized_flow": generalized_mermaid,
                "role_diagrams": role_diagrams,
                #"saved_files": saved_files,
                "execution_time": elapsed_time
            }

            print(f"\n{'='*80}")
            print(f"✓ Pipeline completed successfully in {elapsed_time:.2f} seconds")
            print(f"{'='*80}\n")

            return result

        except Exception as e:
            print(f"\n{'='*80}")
            print(f"✗ Pipeline failed with error: {e}")
            print(f"{'='*80}\n")

            return {
                "status": "error",
                "feature_query": feature_query,
                "error": str(e),
                "execution_time": time.time() - start_time
            }


if __name__ == "__main__":
    # Set up logging to capture prints and errors into a timestamped log file
    try:
        class StreamToLogger(object):
            """Fake file-like stream object that redirects writes to a logger."""
            def __init__(self, logger, level=logging.INFO):
                self.logger = logger
                self.level = level

            def write(self, buf):
                if not buf:
                    return
                for line in buf.rstrip().splitlines():
                    self.logger.log(self.level, line.rstrip())

            def flush(self):
                return

        base_dir = os.path.dirname(__file__)
        log_dir = os.path.join(base_dir, "flow_output", "log")
        os.makedirs(log_dir, exist_ok=True)
        log_filename = os.path.join(log_dir, f"log_{datetime.now().strftime('%Y%m%d-%H%M%S')}.txt")

        # Configure logging to file and console
        handlers = [logging.FileHandler(log_filename, encoding='utf-8'), logging.StreamHandler(sys.__stdout__)]
        logging.basicConfig(level=logging.INFO, handlers=handlers, format='%(asctime)s [%(levelname)s] %(message)s')
        logger = logging.getLogger('FlowWithRulesAndRoles')

        # Redirect stdout/stderr so existing print() calls are captured
        sys.stdout = StreamToLogger(logger, logging.INFO)
        sys.stderr = StreamToLogger(logger, logging.ERROR)

        logging.info(f"Logs will be written to: {log_filename}")
    except Exception as e:
        # If logging setup fails, print to original stdout/stderr
        print(f"Failed to set up logging: {e}")

    # CLI usage: require precomputed roles, rules and functionality files.
    ap = argparse.ArgumentParser(description="FlowWithRulesAndRoles (file-driven)")
    ap.add_argument("--feature", required=True, help="Feature name to generate flow for")
    ap.add_argument("--roles-file", required=True, help="Path to precomputed roles file (roles_{suffix}.md or JSON)")
    ap.add_argument("--rules-file", required=True, help="Path to precomputed business rules file (JSON)")
    ap.add_argument("--functionality-file", required=True, help="Path to precomputed functionality analysis file (scenario_doc_{suffix}.md or JSON)")
    ap.add_argument("--output-dir", required=False, default="flow_output")
    ap.add_argument("--prompt-file", required=False)
    ap.add_argument("--max-tokens-general", type=int, default=20000)
    ap.add_argument("--max-tokens-role", type=int, default=25000)

    args = ap.parse_args()

    flow_generator = FlowWithRulesAndRoles(
        roles_file_path=args.roles_file,
        rules_file_path=args.rules_file,
        functionality_file_path=args.functionality_file,
        output_dir=args.output_dir,
        prompt_file=args.prompt_file,
        max_tokens_general=args.max_tokens_general,
        max_tokens_role=args.max_tokens_role,
    )

    # Optionally load events JSON if present in user's Downloads (keeps prior behavior)
    cleaned_json_path = os.path.expanduser("~/Downloads/app_json_Logout.json")
    if os.path.exists(cleaned_json_path):
        try:
            with open(cleaned_json_path, 'r') as f:
                cleaned_data = json.load(f)
                if isinstance(cleaned_data, dict) and "events" in cleaned_data:
                    flow_generator.events_data = cleaned_data["events"]
                    print(f"✓ Loaded {len(flow_generator.events_data)} events from {cleaned_json_path}")
        except Exception:
            pass

    result = flow_generator.run(feature_query=args.feature, similarity_threshold=0.4)

    if result.get("status") == "success":
        print("\n" + "=" * 80)
        print("GENERALIZED FLOW")
        print("=" * 80)
        print(result.get("generalized_flow") or "")

        print("\n" + "=" * 80)
        print("ROLE-SPECIFIC DIAGRAMS")
        print("=" * 80)
        for role, diagram in result.get("role_diagrams", {}).items():
            print(f"\n--- {role} ---")
            if isinstance(diagram, dict):
                mer = diagram.get('mermaid', '')
                to_print = mer[:500] + "..." if len(mer) > 500 else mer
                print(to_print)
            else:
                print(diagram[:500] + "..." if len(diagram) > 500 else diagram)

        print("\n" + "=" * 80)
        print("SAVED FILES")
        print("=" * 80)
        for file_key, file_path in result["saved_files"].items():
            print(f"  {file_key}: {file_path}")

    else:
        print(f"\nError: {result['error']}")

    
