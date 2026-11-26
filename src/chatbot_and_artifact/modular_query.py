import os
import json
import time
import random

from dotenv import load_dotenv
import lancedb
from typing import List, Tuple, Any, Optional
import tiktoken

from src.chatbot_and_artifact.AzureEmbeddingModel import AzureEmbeddingModel
from src.chatbot_and_artifact.AzureLLMModel import AzureLLMModel
# from StopwordRemover import EmbeddingBasedStopwordCleaner

load_dotenv()


class CodeFunctionalityAnalyzer:
    def __init__(
            self,
            collection_name: str = "functional_doc_embeddings",
            lancedb_path: str = "C:/qa-coverage-ai/mss-qe-scripts-generator-workflow/src/chatbot_and_artifact/lancedb_store",
            top_k: int = 10,
            max_summary_chars: int = 1000,
            chunk_size: int = 5,
            max_prompt_tokens: int = 20000,  # Conservative limit for context
            max_retry_attempts: int = 3,
            retry_delay: int = 5,
            api_call_delay: int = 2,
    ):
        self.collection_name = collection_name
        self.lancedb_path = lancedb_path
        self.top_k = top_k
        self.max_summary_chars = max_summary_chars
        self.chunk_size = chunk_size
        self.max_prompt_tokens = max_prompt_tokens
        self.max_retry_attempts = max_retry_attempts
        self.retry_delay = retry_delay
        self.api_call_delay = api_call_delay

        # Initialize Azure models
        self.azure_embedding = AzureEmbeddingModel()
        self.azure_llm = AzureLLMModel()
        # self.swremover = EmbeddingBasedStopwordCleaner()

        # Initialize LanceDB
        self.db = lancedb.connect(self.lancedb_path)
        self.collection = self.db[self.collection_name]

        # Initialize tokenizer (using cl100k_base which is used by GPT-4)
        try:
            self.tokenizer = tiktoken.get_encoding("cl100k_base")
        except Exception as e:
            print(f"Warning: Could not load tokenizer: {e}")
            self.tokenizer = None

    def count_tokens(self, text: str) -> int:
        """Count tokens in text using tiktoken."""
        if self.tokenizer is None:
            # Fallback: rough estimate (1 token ≈ 4 characters)
            return len(text) // 4
        return len(self.tokenizer.encode(text))

    def call_llm_with_retry(
            self,
            messages: List[dict],
            max_tokens: int = 1500,
            top_p: float = 1.0,
            temperature: float = 0.7,
            operation_name: str = "LLM call"
    ) -> Optional[str]:
        """
        Call LLM with retry logic and rate limiting.

        Args:
            messages: List of message dictionaries
            max_tokens: Maximum tokens for response
            top_p: Top-p sampling parameter
            temperature: Temperature parameter
            operation_name: Description of the operation for logging

        Returns:
            Response text or None if all retries failed
        """
        for attempt in range(1, self.max_retry_attempts + 1):
            try:
                # Add delay before API call (except first call)
                if attempt > 1:
                    print(f"Retry attempt {attempt}/{self.max_retry_attempts} for {operation_name}")
                    time.sleep(self.retry_delay * attempt)  # Exponential backoff

                # Make the API call
                response = self.azure_llm.create_completion(
                    messages,
                    max_tokens=max_tokens,
                    top_p=top_p,
                    temperature=temperature
                )

                # Add delay after successful call
                time.sleep(self.api_call_delay)

                return response

            except Exception as e:
                print(f"Error in {operation_name} (attempt {attempt}/{self.max_retry_attempts}): {e}")

                if attempt == self.max_retry_attempts:
                    print(f"All retry attempts failed for {operation_name}")
                    return None

                # Wait before retrying
                time.sleep(self.retry_delay * attempt)

        return None

    def generate_query_variants_and_prompts(self, query_text: str) -> Optional[Tuple[List[str], str, str]]:
        """
        Generate query variants and prompts using LLM based on the original query.

        Args:
            query_text: The original query

        Returns:
            Tuple of (query_variants, partial_analysis_prompt, merge_analysis_prompt) or None
        """
        meta_prompt = f"""You are given a query: "{query_text}". 

Your task is to analyze this query systematically and return exactly three components in JSON format.

COMPONENT 1 - Query Reinterpretations:
Generate reinterpretations of the query for precise document retrieval based on the following functional modules and document template format:

Functional Modules Overview:
1. Investment Subscription Management - Handles the end-to-end workflow for investor subscriptions into alternative investment products, including eligibility checks, document generation, compliance validation, and transaction processing. ()
2. Redemption Processing - Manages investor requests to redeem holdings, including calculation of redemption amounts, validation of redemption windows, document delivery, and integration with custodians for settlement. ()
3. Document Management & Compliance - Facilitates secure storage, generation, approval, and delivery of investment-related documents, including subscription agreements, redemption forms, disclosures, and compliance attestations. ()
4. Reporting & Analytics - Generates performance, compliance, and operational reports for funds, investors, and administrators, supporting both internal dashboards and external regulatory requirements. ()
5. External Integrations - Integrates with external custodians, fund administrators, and financial data providers via APIs, SFTP, and other protocols to synchronize investment data, deliver documents, and automate workflows. ()
6. Fund Administration - Manages fund setup, fund profiles, capital events, share classes, and reporting. Handles workflows for fund creation, updates, and synchronization with external data sources. ()

Document Template:
{{
  "base_path": "[BASE_PATH]",
  "files": ["[FILE_1]", "[FILE_2]", "[FILE_3]"],
  "features": ["[FEATURE_1]", "[FEATURE_2]", "[FEATURE_3]"],
  "functional_modules": [
    {{
        "name": "[MODULE_NAME]",
      "responsibilities": "[MODULE_RESPONSIBILITIES]",
      "key_files": ["[FILE_1]", "[FILE_2]"]
    }}
  ],
  "data_processing": {{
        "data_flow": "[DATA_FLOW_DESCRIPTION]",
    "processing_logic": "[PROCESSING_LOGIC]"
  }},
  "integrations": [
    {{
        "system": "[EXTERNAL_SYSTEM_NAME]",
      "integration_type": "[API/DB/SERVICE]",
      "description": "[INTEGRATION_DESCRIPTION]"
    }}
  ],
  "business_rules": [
    {{
        "rule_id": "[RULE_IDENTIFIER]",
      "description": "[RULE_DESCRIPTION]",
      "validation_logic": "[VALIDATION_LOGIC]"
    }}
  ],
  "pages": [
    {{
        "name": "[PAGE_NAME]",
      "URL": "[ROUTE_PATH]",
      "file_path": "[FILE_PATH]",
      "is_dynamic": "[true/false]",
      "requires_auth": "[true/false]",
      "required_roles": ["[ROLE_1]", "[ROLE_2]"]
    }}
  ],
  "models": [
    {{
        "model_name": "[MODEL_NAME]",
      "model_type": "[MODEL_TYPE]",
      "source_file": "[SOURCE_FILE]",
      "fields": [
        {{
        "name": "[FIELD_NAME]",
          "type": "[FIELD_TYPE]",
          "required": "[true/false]",
          "validation": "[VALIDATION_RULES]"
        }}
      ],
      "maps_to_database_table": "[TABLE_NAME]",
      "related_models": ["[MODEL_1]"]
    }}
  ],
  "endpoints": [
    {{
        "route": "[ENDPOINT_PATH]",
      "method": "[HTTP_METHOD]",
      "action": "[ENDPOINT_ACTION]",
      "source_file": "[FILENAME]"
    }}
  ],
  "metadata": {{
    "technologies": ["[TECH_1]", "[TECH_2]"]
  }},
  "external_dependencies":[DEPENDENCY NAME]
}}

Rules for reinterpretation:
- Expand the query to explicitly reference relevant functional modules
- Make the query more specific by mentioning module responsibilities
- Example: "key modules in the application" becomes:
    ["From the Investment Subscription Management module what are the features, responsibilities and business rules that are most crucial for the working of the application?","From the Redemption Processing module what are the features, responsibilities and business rules that are most crucial for the working of the application?","From the Document Management & Compliance module what are the features, responsibilities and business rules that are most crucial for the working of the application?","From the Reporting & Analytics module what are the features, responsibilities and business rules that are most crucial for the working of the application?","From the External Integrations module what are the features, responsibilities and business rules that are most crucial for the working of the application?","From the Frontend UI module what are the features, responsibilities and business rules that are most crucial for the working of the application?","From the Fund Administration module what are the features, responsibilities and business rules that are most crucial for the working of the application?" ]
- Example: "api and screens/pages in investment module" becomes:
    ["What are apis/endpoints/routes used in the Investment Subscription Management module?", "What are the screens/pages/frontend URLs that a user uses to access Investment Subscription management module?"]
- Generate reinterpretations in alphabetical order by first word to ensure consistency
- Limit to 10-12 reinterpretations maximum

COMPONENT 2 - Partial Response Prompt:
Create a prompt that instructs an expert analyst to extract relevant information from a document chunk. The prompt must:
- Direct the analyst to examine the query and document chunk
- Request identification of all relevant information
- Require the analyst to extract all the specific details that address the query
- Ensure comprehensive coverage of pertinent information from the chunk

COMPONENT 3 - Final Response Prompt:
Create a prompt that instructs an expert to synthesize partial analyses into a final answer. The prompt must:
- Direct the expert to review all partial analyses
- Request synthesis of relevant information
- Require a precise, well-informed answer to the original query
- Ensure the response directly addresses the query while also expanding on the details

OUTPUT FORMAT:
Return ONLY a JSON array with exactly three elements in this order:
[["reinterpretation_1", "reinterpretation_2", ..., "reinterpretation_n"], "partial_response_prompt", "final_response_prompt"]

No additional text, explanation, or formatting outside the JSON array."""


        messages = [{"role": "user", "content": meta_prompt}]
        response = self.call_llm_with_retry(
            messages,
            max_tokens=1500
        )

        if response is None:
            print("Failed to generate query variants after all retries")
            return None

        # Parse the response
        try:
            response_clean = response.strip()
            if response_clean.startswith("```json"):
                response_clean = response_clean[7:]
            if response_clean.startswith("```"):
                response_clean = response_clean[3:]
            if response_clean.endswith("```"):
                response_clean = response_clean[:-3]
            response_clean = response_clean.strip()

            parsed = json.loads(response_clean)

            if not isinstance(parsed, list) or len(parsed) != 3:
                raise ValueError("Response must be a list with exactly 3 elements")

            query_variants = parsed[0]
            partial_prompt_template = parsed[1]
            merge_prompt_template = parsed[2]

            if not isinstance(query_variants, list):
                raise ValueError("First element must be a list of query variants")

            # print(f"Generated {len(query_variants)} query variants")
            # print(f"Query variants: {query_variants}")

            return query_variants, partial_prompt_template, merge_prompt_template

        except (json.JSONDecodeError, ValueError, IndexError) as e:
            print(f"Error parsing LLM response: {e}")
            print(f"Response was: {response}")
            return None

    def embed_query(self, query_text: str):
        """Embed query text using Azure embedding model."""
        return self.azure_embedding.embed_text(query_text)

    def search_summaries(self, query_variants: List[str], original_query: str):
        """
        Search for relevant summaries using HNSW with multiple query variants.

        Args:
            query_variants: List of query variant strings
            original_query: The original query text

        Returns:
            results: List of matched results (deduplicated)
            chunks: Results split into chunks
        """
        all_results = []
        seen_file_ids = set()

        # Search with original query
        queries_to_search = [original_query] + query_variants

        for query_text in queries_to_search:
            query_emb = self.embed_query(query_text)
            results = self.collection.search(query_emb).limit(self.top_k).to_list()

            # Add results, avoiding duplicates
            for r in results:
                file_id = r['file_id']
                if file_id not in seen_file_ids:
                    all_results.append(r)
                    seen_file_ids.add(file_id)

        # Limit to top_k total results
        all_results = all_results[:self.top_k]

        # print(f"Retrieved {len(all_results)} unique documents")

        # Create chunks
        matched_summaries = []
        for r in all_results:
            text_field = r.get('summary') or r.get('chunk_text', '')
            matched_summaries.append(
                f"File: {r['file_id']}\nSummary: {text_field}"
            )
        chunks = [matched_summaries[i:i + self.chunk_size]
                  for i in range(0, len(matched_summaries), self.chunk_size)]

        return all_results, chunks

    def select_random_summary_chunk(self, all_results: List[dict]) -> Tuple[List[str], str]:
        """
        Randomly select documents from all_results that fit within max_prompt_tokens.

        Args:
            all_results: List of all retrieved documents

        Returns:
            Tuple of (selected_summaries, combined_context_str)
        """
        if not all_results:
            return [], ""

        # Shuffle to randomize selection
        shuffled_results = random.sample(all_results, len(all_results))

        # Template for the summary prompt (approximate tokens)
        summary_prompt_template = """You are an expert analyst. Your task is to provide a comprehensive summary of the following document chunks. Do NOT attempt to answer any query - simply summarize the content, key features, modules, and important details present in these documents.

Documents:
"""

        template_tokens = self.count_tokens(summary_prompt_template)
        available_tokens = self.max_prompt_tokens - template_tokens - 500  # Reserve 500 for response

        selected_summaries = []
        current_tokens = 0

        for r in shuffled_results:
            text_field = r.get('summary') or r.get('chunk_text', '')
            item_text = f"File: {r['file_id']}\nSummary: {text_field}"
            item_tokens = self.count_tokens(item_text)

            if current_tokens + item_tokens <= available_tokens:
                selected_summaries.append(item_text)
                current_tokens += item_tokens
            else:
                # Check if we can fit at least one item
                if len(selected_summaries) == 0 and item_tokens <= available_tokens:
                    selected_summaries.append(item_text)
                break

        combined_context = "\n\n".join(selected_summaries)
        # print(f"Selected {len(selected_summaries)} random documents for summary ({current_tokens} tokens)")

        return selected_summaries, combined_context

    def generate_random_chunk_summary(self, random_chunk_context: str) -> Optional[str]:
        """
        Generate a summary for the randomly selected chunk.

        Args:
            random_chunk_context: Combined context of randomly selected documents

        Returns:
            Summary text or None if generation fails
        """
        if not random_chunk_context:
            return None

        summary_prompt = f"""You are an expert analyst. Your task is to provide a comprehensive summary of the following document chunks. Do NOT attempt to answer any query - simply summarize the content, key features, modules, and important details present in these documents.

Documents:
{random_chunk_context}

Provide a detailed summary covering:
- Key modules and components mentioned
- Main features and functionalities
- Important business rules or logic
- Data models and structures
- API endpoints and routes
- Any other significant technical details"""

        # print("\nGenerating summary for random chunk...")

        response = self.call_llm_with_retry(
            [{"role": "user", "content": summary_prompt}],
            max_tokens=self.max_prompt_tokens,
            top_p=0.5,
            temperature=0.7,
            operation_name="Summary generation"
        )

        if response is None:
            print("Warning: Failed to generate random chunk summary.")
            return None

        # Save the summary
        # path = self.save_analysis("random_chunk_summary", response)
        # print(f"Random chunk summary saved to: {path}")

        return response

    def save_analysis(self, query_text: str, analysis: str, output_dir: str = "query_results_lance"):
        """Save analysis to markdown file."""
        os.makedirs(output_dir, exist_ok=True)
        timestr = time.strftime("%Y%m%d-%H%M%S")
        safe_filename = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in query_text)
        output_path = os.path.join(output_dir, f"{safe_filename[:10]}__{timestr}.md")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(f"Query: {query_text}\n\n{analysis}")
        return output_path

    def split_chunk_if_needed(self, chunk: List[str], template: str, query_text: str, idx: int) -> List[List[str]]:
        """
        Split a chunk into smaller sub-chunks if it exceeds token limits.

        Args:
            chunk: List of document summaries
            template: The prompt template
            query_text: The query
            idx: Chunk index for logging

        Returns:
            List of sub-chunks that fit within token limits
        """
        chunk_context = "\n\n".join(chunk)
        prompt = f"""{template}
Query: {query_text}

Context (summaries of chunk {idx}):
{chunk_context}
"""
        prompt_tokens = self.count_tokens(prompt)

        if prompt_tokens <= self.max_prompt_tokens:
            return [chunk]

        # Need to split the chunk
        # print(f"Chunk {idx} exceeds token limit ({prompt_tokens} tokens). Splitting...")

        # Calculate how many sub-chunks we need
        template_query_tokens = self.count_tokens(f"{template}\nQuery: {query_text}\n\nContext (summaries of chunk {idx}):\n")
        available_tokens = self.max_prompt_tokens - template_query_tokens - 100

        # Split into smaller groups
        sub_chunks = []
        current_sub_chunk = []
        current_tokens = 0

        for item in chunk:
            item_tokens = self.count_tokens(item)

            if current_tokens + item_tokens > available_tokens and current_sub_chunk:
                # Save current sub-chunk and start new one
                sub_chunks.append(current_sub_chunk)
                current_sub_chunk = [item]
                current_tokens = item_tokens
            else:
                current_sub_chunk.append(item)
                current_tokens += item_tokens

        if current_sub_chunk:
            sub_chunks.append(current_sub_chunk)

        # print(f"Split chunk {idx} into {len(sub_chunks)} sub-chunks")
        return sub_chunks

    def analyze_chunks(self, query_text: str, chunks: List[List[str]], partial_prompt_template: str):
        """
        Analyze chunks using Azure LLM with generated prompt.
        Automatically splits chunks that exceed token limits.

        Args:
            query_text: The original query
            chunks: List of chunk lists
            partial_prompt_template: The prompt template generated by LLM
        """
        partial_analyses = []

        for idx, chunk in enumerate(chunks, 1):
            # Check if chunk needs to be split
            sub_chunks = self.split_chunk_if_needed(chunk, partial_prompt_template, query_text, idx)

            for sub_idx, sub_chunk in enumerate(sub_chunks, 1):
                chunk_context = "\n\n".join(sub_chunk)

                chunk_label = f"{idx}.{sub_idx}" if len(sub_chunks) > 1 else str(idx)

                # Construct the full prompt using the template
                prompt = f"""{partial_prompt_template}
Query: {query_text}

Context (summaries of chunk {chunk_label}):
{chunk_context}
"""

                prompt_tokens = self.count_tokens(prompt)
                # print(f"Chunk {chunk_label} prompt tokens: {prompt_tokens}")

                # path = self.save_analysis(f"chunk_{chunk_label}_prompt", prompt)
                # print(f"Chunk {chunk_label} prompt saved to: {path}")

                response = self.call_llm_with_retry(
                    [{"role": "user", "content": prompt}],
                    max_tokens=self.max_prompt_tokens,
                    top_p=0.5,
                    temperature=0.7,
                    operation_name=f"Chunk {chunk_label} analysis"
                )

                if response is None:
                    print(f"Warning: Failed to analyze chunk {chunk_label}. Using empty response.")
                    response = f"[Analysis failed for chunk {chunk_label}]"

                partial_analyses.append(response)
                # path2 = self.save_analysis(f"chunk_{chunk_label}_response", response)
                # print(f"Chunk {chunk_label} response saved to: {path2}")

        return partial_analyses

    def merge_analyses_hierarchical(self, query_text: str, partial_analyses: List[str],
                                    merge_prompt_template: str, random_summary: Optional[str] = None):
        """
        Merge partial analyses using a hierarchical approach if they exceed token limits.
        This prevents information loss by merging in stages.

        Args:
            query_text: The original query
            partial_analyses: List of partial analysis texts
            merge_prompt_template: The prompt template generated by LLM
            random_summary: Optional summary of random chunk to include in context
        """
        if len(partial_analyses) == 0:
            return "No analyses to merge."

        if len(partial_analyses) == 1 and random_summary is None:
            return partial_analyses[0]

        # Prepare the combined analyses
        combined_analyses = "\n\n".join(partial_analyses)

        # Add random summary as additional context if available
        context_section = ""
        if random_summary:
            context_section = f"""

Additional Context (General System Overview):
{random_summary}
"""

        # Try to merge all at once first
        prompt = f"""{merge_prompt_template}
Query: {query_text}

Partial analyses:
{combined_analyses}{context_section}
"""

        prompt_tokens = self.count_tokens(prompt)
        # print(f"Merge prompt tokens: {prompt_tokens}")

        # If it fits, merge all at once
        if prompt_tokens <= self.max_prompt_tokens:
            # path = self.save_analysis("final_prompt", prompt)
            # print(f"Final prompt saved to: {path}")

            final_response = self.call_llm_with_retry(
                [{"role": "user", "content": prompt}],
                max_tokens=self.max_prompt_tokens,
                top_p=0,
                temperature=0.1,
                operation_name="Final analysis merge"
            )

            if final_response is None:
                # print("Warning: Failed to merge analyses. Returning concatenated partial analyses.")
                final_response = "# Analysis Failed to Merge\n\n" + combined_analyses

            return final_response

        # If too large, use hierarchical merging
        # print(f"Partial analyses too large ({prompt_tokens} tokens). Using hierarchical merging...")

        # Calculate how many analyses we can merge at once
        template_query_tokens = self.count_tokens(f"{merge_prompt_template}\nQuery: {query_text}\n\nPartial analyses:\n")
        # Account for context section in available tokens
        context_tokens = self.count_tokens(context_section) if random_summary else 0
        available_tokens = self.max_prompt_tokens - template_query_tokens - context_tokens - 100

        # Group analyses into batches that fit within token limit
        batches = []
        current_batch = []
        current_tokens = 0

        for analysis in partial_analyses:
            analysis_tokens = self.count_tokens(analysis)

            # Add separator tokens
            separator_tokens = self.count_tokens("\n\n")

            if current_tokens + analysis_tokens + separator_tokens > available_tokens and current_batch:
                batches.append(current_batch)
                current_batch = [analysis]
                current_tokens = analysis_tokens
            else:
                current_batch.append(analysis)
                current_tokens += analysis_tokens + separator_tokens

        if current_batch:
            batches.append(current_batch)

        # print(f"Created {len(batches)} batches for hierarchical merging")

        # Merge each batch (without random summary in intermediate merges)
        merged_batches = []
        for batch_idx, batch in enumerate(batches, 1):
            # print(f"Merging batch {batch_idx}/{len(batches)} ({len(batch)} analyses)...")

            batch_combined = "\n\n".join(batch)
            batch_prompt = f"""{merge_prompt_template}
Query: {query_text}

Partial analyses (batch {batch_idx}/{len(batches)}):
{batch_combined}
"""

            # path = self.save_analysis(f"merge_batch_{batch_idx}_prompt", batch_prompt)
            # print(f"Batch {batch_idx} merge prompt saved to: {path}")

            batch_response = self.call_llm_with_retry(
                [{"role": "user", "content": batch_prompt}],
                max_tokens=self.max_prompt_tokens,
                top_p=0,
                temperature=0.1,
                operation_name=f"Batch {batch_idx} merge"
            )

            if batch_response is None:
                # print(f"Warning: Failed to merge batch {batch_idx}. Using concatenated analyses.")
                batch_response = f"# Batch {batch_idx} (merge failed)\n\n" + batch_combined

            merged_batches.append(batch_response)

            # path2 = self.save_analysis(f"merge_batch_{batch_idx}_response", batch_response)
            # print(f"Batch {batch_idx} merge response saved to: {path2}")

        # If we still have multiple merged batches, merge them recursively
        # Only add random_summary in the final merge
        if len(merged_batches) > 1:
            # print(f"Recursively merging {len(merged_batches)} batch results...")
            return self.merge_analyses_hierarchical(query_text, merged_batches,
                                                    merge_prompt_template, random_summary)
        else:
            # Final merge - include random summary if we have it
            if random_summary:
                final_prompt = f"""{merge_prompt_template}
Query: {query_text}

Partial analyses:
{merged_batches[0]}{context_section}
"""
                # path = self.save_analysis("final_prompt_with_context", final_prompt)
                # print(f"Final prompt with context saved to: {path}")

                final_response = self.call_llm_with_retry(
                    [{"role": "user", "content": final_prompt}],
                    max_tokens=self.max_prompt_tokens,
                    top_p=0,
                    temperature=0.1,
                    operation_name="Final merge with context"
                )

                return final_response if final_response else merged_batches[0]

            return merged_batches[0]

    def merge_analyses(self, query_text: str, partial_analyses: List[str],
                       merge_prompt_template: str, random_summary: Optional[str] = None):
        """
        Merge partial analyses using Azure LLM with generated prompt.
        Uses hierarchical merging if content exceeds token limits.

        Args:
            query_text: The original query
            partial_analyses: List of partial analysis texts
            merge_prompt_template: The prompt template generated by LLM
            random_summary: Optional summary of random chunk to include
        """
        return self.merge_analyses_hierarchical(query_text, partial_analyses,
                                                merge_prompt_template, random_summary)

    def _load_inspect_prompt(self, name: str) -> str:
        """Load a prompt file from repo-level `prompts/inspect/{name}.prompt`.

        Returns the prompt text or empty string if not found.
        """
        try:
            repo_prompt = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'prompts', 'inspect', f"{name}.prompt"))
            if os.path.exists(repo_prompt):
                with open(repo_prompt, 'r', encoding='utf-8') as f:
                    return f.read()
        except Exception as e:
            print(f"Error loading inspect prompt {name}: {e}")
        return ""

    def run(self, query_text: str):
        """
        Run the full analysis pipeline.

        Args:
            query_text: Query string describing the functionality to analyze

        Returns:
            final_analysis: The merged analysis text
            time_taken: Time taken for retrieval
        """
        # Step 1: Generate query variants and prompts
        start_time = time.time()
        # print("Generating query variants and prompts...")
        result = self.generate_query_variants_and_prompts(query_text)

        if result is None:
            print("Failed to generate query variants. Aborting.")
            return None, 0

        query_variants, partial_prompt_template, merge_prompt_template = result

        # Step 2: Perform HNSW retrieval with all query variants
        # print("\nPerforming retrieval...")
        results, chunks = self.search_summaries(query_variants, query_text)

        # Step 2.5: Select random chunk and generate summary
        # print("\nSelecting random chunk for general summary...")
        random_summaries, random_context = self.select_random_summary_chunk(results)
        random_chunk_summary = self.generate_random_chunk_summary(random_context)

        # Step 3: Analyze chunks using generated prompt
        # print("\nAnalyzing chunks...")
        partial_analyses = self.analyze_chunks(query_text, chunks, partial_prompt_template)

        # Step 4: Merge analyses using generated prompt (including random summary)
        # print("\nMerging analyses...")
        final_analysis = self.merge_analyses(query_text, partial_analyses,
                                             merge_prompt_template, random_chunk_summary)

        # print(final_analysis)
        final_analysis = final_analysis.removeprefix("```md").removeprefix("```markdown").removesuffix("```")
        # print(final_analysis)

        # output_path = self.save_analysis(query_text, final_analysis)
        # print(f"Analysis saved to: {output_path}")

        time_taken = time.time() - start_time
        # print(f"--- {time_taken} seconds ---")

        return final_analysis, time_taken

    def run_with_inspect_prompt(self, query_text: str):
        """
        Same as `run()` but use the repository `prompts/inspect/scenario_doc.prompt`
        as the final merge prompt instead of the LLM-generated merge template.
        """
        # Step 1: Generate query variants and prompts (we still use generated partial prompt)
        start_time = time.time()
        # print("Generating query variants and prompts...")
        result = self.generate_query_variants_and_prompts(query_text)

        if result is None:
            # print("Failed to generate query variants. Aborting.")
            return None, 0

        query_variants, partial_prompt_template, _ = result

        # Step 2: Perform HNSW retrieval with all query variants
        # print("\nPerforming retrieval...")
        results, chunks = self.search_summaries(query_variants, query_text)

        # Step 2.5: Select random chunk and generate summary
        # print("\nSelecting random chunk for general summary...")
        random_summaries, random_context = self.select_random_summary_chunk(results)
        random_chunk_summary = self.generate_random_chunk_summary(random_context)

        # Step 3: Analyze chunks using generated partial prompt
        # print("\nAnalyzing chunks...")
        partial_analyses = self.analyze_chunks(query_text, chunks, partial_prompt_template)

        # Step 4: Merge analyses using repo inspect prompt (scenario_doc.prompt)
        # print("\nMerging analyses using inspect prompt...")
        inspect_prompt = self._load_inspect_prompt('scenario_doc')
        if not inspect_prompt:
            # print("Inspect prompt 'scenario_doc' not found in prompts/inspect. Aborting merge.")
            return None, time.time() - start_time

        final_analysis = self.merge_analyses_hierarchical(query_text, partial_analyses, inspect_prompt, random_chunk_summary)

        # print(final_analysis)
        final_analysis = final_analysis.removeprefix("```md").removeprefix("```markdown").removesuffix("```")
        # print(final_analysis)

        time_taken = time.time() - start_time
        # print(f"--- {time_taken} seconds ---")

        return final_analysis, time_taken


if __name__ == "__main__":
    # Example usage
    analyzer = CodeFunctionalityAnalyzer(
        max_prompt_tokens=20000,
        max_retry_attempts=3,
        retry_delay=16,
        api_call_delay=5,
        top_k=100
    )
    start_time = time.time()
    # result, t = analyzer.run("What are the dependencies that affect the process of creating a single fund investment?")
    result, t = analyzer.run("What are the endpoints and pages that are related to investments and what files are they from?")
    total_time = time.time()-start_time
    # print(total_time)
    if result:
        print("\n" + "="*80)
        print("FINAL RESULT")
        print("="*80)
        print(result)
        print(f"\nTime taken: {t} seconds")
    else:
        print("\nAnalysis failed after all retry attempts.")