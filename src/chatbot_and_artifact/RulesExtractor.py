"""
RulesExtractor: Extracts business rules from JSON, creates embeddings in LanceDB,
and provides similarity search and LLM-based formatting capabilities.

Usage:
    extractor = RulesExtractor(
        rules_json_path="business_rules_output/all_business_rules.json",
        collection_name="business_rules_embeddings",
        prompt_path="rules_prompt.txt",
        template_path="rules_template.txt"
    )
    
    # Initialize embeddings in LanceDB
    extractor.initialize_embeddings()
    
    # Search for rules by feature
    rules = extractor.search_rules_by_feature("user authentication", top_k=5)
    
    # Format with LLM
    formatted = extractor.format_with_llm(rules, template_type="rules")
"""

import os
import json
import time
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime
import numpy as np
import lancedb
import pyarrow as pa

from dotenv import load_dotenv
from src.chatbot_and_artifact.AzureEmbeddingModel import AzureEmbeddingModel
from src.chatbot_and_artifact.AzureLLMModel import AzureLLMModel

load_dotenv()


class RulesExtractor:
    """
    Extracts business rules from JSON, creates embeddings in LanceDB,
    and provides similarity search and LLM-based formatting.
    """

    def __init__(
            self,
            rules_json_path: str = "business_rules_output/all_business_rules.json",
            collection_name: str = "business_rules_embeddings",
            lancedb_path: str = "./lancedb_store",
            output_dir: str = "rules_output",
            prompt_path: str = "",
            template_path: str = "",
            chunk_size: int = 10000,
            use_hnsw: bool = True,
    ):
        """
        Initialize the RulesExtractor.

        Args:
            rules_json_path: Path to the business rules JSON file
            collection_name: Name of the LanceDB collection
            lancedb_path: Path to LanceDB storage
            output_dir: Directory to save extracted rules and results
            prompt_path: Path to the prompt template file
            template_path: Path to the output template file
            chunk_size: Maximum characters per chunk
            use_hnsw: Whether to create HNSW index for faster search
        """
        self.rules_json_path = rules_json_path
        self.collection_name = collection_name
        self.lancedb_path = lancedb_path
        self.output_dir = output_dir
        self.prompt_path = prompt_path
        self.template_path = template_path
        self.chunk_size = chunk_size
        self.use_hnsw = use_hnsw

        # Initialize Azure models
        self.embedding_model = AzureEmbeddingModel()
        self.llm_model = AzureLLMModel()
        self.dim = self.embedding_model.get_dim()

        # Initialize LanceDB
        self.db = lancedb.connect(self.lancedb_path)

        # Create output directory
        os.makedirs(self.output_dir, exist_ok=True)

        # Cache for rules
        self._all_rules_cache: Optional[Dict[str, Dict[str, Any]]] = None
        self._embeddings_initialized = False

        # Paths for output files
        self.search_results_path = os.path.join(self.output_dir, "search_results.json")
        self.formatted_results_path = os.path.join(self.output_dir, "formatted_results.json")

    # ==================== Loading and Caching ====================

    def load_rules_json(self, force_refresh: bool = False) -> Dict[str, Dict[str, Any]]:
        """
        Load business rules from JSON file.

        Args:
            force_refresh: Force reload from file even if cached

        Returns:
            Dictionary of rules keyed by rule_id
        """
        if self._all_rules_cache is not None and not force_refresh:
            print(f"Returning cached rules ({len(self._all_rules_cache)} rules)")
            return self._all_rules_cache

        if not os.path.exists(self.rules_json_path):
            raise FileNotFoundError(f"Rules JSON file not found: {self.rules_json_path}")

        print(f"Loading rules from: {self.rules_json_path}")
        try:
            with open(self.rules_json_path, 'r', encoding='utf-8') as f:
                self._all_rules_cache = json.load(f)
            print(f" Loaded {len(self._all_rules_cache)} business rules")
            return self._all_rules_cache
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in rules file: {e}")

    def load_prompt(self) -> str:
        """Load the prompt template from file."""
        # If an explicit prompt_path was provided, prefer it
        if self.prompt_path and os.path.exists(self.prompt_path):
            try:
                with open(self.prompt_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"Error loading prompt from {self.prompt_path}: {e}")

        # Otherwise prefer repo-level prompts/inspect/business_rules.prompt
        repo_prompt = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'prompts', 'inspect', 'business_rules.prompt'))
        if os.path.exists(repo_prompt):
            try:
                with open(repo_prompt, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"Error loading repo prompt {repo_prompt}: {e}")

        print(f"  Prompt file not found: {self.prompt_path or repo_prompt}")
        return ""

    def load_template(self) -> str:
        """Load the output template from file."""
        # If explicit template_path is provided and exists, use it
        if self.template_path and os.path.exists(self.template_path):
            try:
                with open(self.template_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"Error loading template from {self.template_path}: {e}")

        # Otherwise look for a repo-level template in prompts/inspect
        repo_template = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'prompts', 'inspect', 'business_rules.template'))
        if os.path.exists(repo_template):
            try:
                with open(repo_template, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"Error loading repo template {repo_template}: {e}")

        print(f"  Template file not found: {self.template_path or repo_template}")
        return ""

    # ==================== Chunking ====================

    def _estimate_tokens(self, text: str) -> int:
        """Estimate token count using character heuristic (1 token ≈ 4 chars)."""
        return len(text) // 4

    def chunk_rule_to_chunks(self, rule_id: str, rule_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Chunk a single rule into embeddings-ready chunks.

        Each chunk contains the complete rule info to preserve context.
        For large rules, creates multiple chunks with sequential indicators.

        Args:
            rule_id: The rule ID
            rule_data: The rule data dictionary

        Returns:
            List of chunk dictionaries, each with rule_id and content
        """
        chunks = []

        # Serialize the entire rule as JSON
        rule_json = json.dumps({rule_id: rule_data}, indent=2)

        # If the rule is small enough, return as single chunk
        if len(rule_json) <= self.chunk_size:
            chunks.append({
                "rule_id": rule_id,
                "chunk_index": 0,
                "total_chunks": 1,
                "content": rule_json,
                "original_data": rule_data
            })
        else:
            # Split into multiple chunks
            # Strategy: split by rule fields or character limit
            sub_chunks = []
            for i in range(0, len(rule_json), self.chunk_size):
                sub_chunks.append(rule_json[i:i + self.chunk_size])

            for idx, chunk_text in enumerate(sub_chunks):
                chunks.append({
                    "rule_id": rule_id,
                    "chunk_index": idx,
                    "total_chunks": len(sub_chunks),
                    "content": chunk_text,
                    "original_data": rule_data if idx == 0 else {}  # Store full data only in first chunk
                })

        return chunks

    # ==================== Embedding Generation ====================

    def initialize_embeddings(self, force_refresh: bool = False) -> int:
        """
        Load business rules, chunk them, generate embeddings, and store in LanceDB.

        Args:
            force_refresh: Force recreate embeddings even if collection exists

        Returns:
            Number of chunks created and stored
        """
        print(f"\n{'='*70}")
        print("🔹 Initializing Business Rules Embeddings")
        print(f"{'='*70}")

        # Check if embeddings already exist and skip if not force_refresh
        if not force_refresh and self.collection_name in self.db.table_names():
            print(f" Embeddings already exist in collection '{self.collection_name}'")
            print(f" Skipping initialization (use force_refresh=True to recreate)")
            self._embeddings_initialized = True
            return 0

        start_time = time.time()

        # Load rules
        rules = self.load_rules_json(force_refresh=force_refresh)
        if not rules:
            print(" No rules loaded")
            return 0

        print(f" Processing {len(rules)} business rules...")

        # Chunk all rules
        all_chunks = []
        chunk_id_counter = 0

        for rule_id, rule_data in rules.items():
            chunks = self.chunk_rule_to_chunks(rule_id, rule_data)
            for chunk in chunks:
                chunk["chunk_id"] = f"rule_{rule_id}_chunk_{chunk['chunk_index']}"
                all_chunks.append(chunk)
                chunk_id_counter += 1

        print(f" Created {len(all_chunks)} chunks from {len(rules)} rules")

        # Generate embeddings
        print("🔹 Generating embeddings...")
        chunk_texts = [chunk["content"] for chunk in all_chunks]
        embeddings = self._generate_embeddings_batch(chunk_texts)

        print(f" Generated {len(embeddings)} embeddings with dimension {self.dim}")

        # Prepare data for LanceDB
        print("🔹 Preparing data for LanceDB...")
        data = []
        for i, chunk in enumerate(all_chunks):
            data.append({
                "chunk_id": chunk["chunk_id"],
                "rule_id": chunk["rule_id"],
                "chunk_index": chunk["chunk_index"],
                "total_chunks": chunk["total_chunks"],
                "content": chunk["content"],
                "original_data_json": json.dumps(chunk["original_data"]),
                "vector": embeddings[i]
            })

        # Store in LanceDB
        print("🔹 Storing embeddings in LanceDB...")
        self._store_in_lancedb(data, force_refresh=force_refresh)

        self._embeddings_initialized = True

        elapsed_time = time.time() - start_time
        print(f"\n{'='*70}")
        print(f" Embeddings initialized successfully!")
        print(f"   Total chunks: {len(all_chunks)}")
        print(f"   Embedding dimension: {self.dim}")
        print(f"   Collection name: {self.collection_name}")
        print(f"   Time taken: {elapsed_time:.2f} seconds")
        print(f"{'='*70}\n")

        return len(all_chunks)

    def _generate_embeddings_batch(self, texts: List[str], batch_size: int = 50) -> List[List[float]]:
        """
        Generate embeddings for a list of texts in batches.

        Args:
            texts: List of texts to embed
            batch_size: Number of texts per batch

        Returns:
            List of embedding vectors
        """
        all_embeddings = []

        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            batch_num = i // batch_size + 1
            total_batches = (len(texts) - 1) // batch_size + 1

            print(f"   Batch {batch_num}/{total_batches}...", end=" ", flush=True)

            try:
                batch_embeddings = self.embedding_model.embed_texts(batch)
                all_embeddings.extend(batch_embeddings.tolist())
                print("✓")
            except Exception as e:
                print(f" Error: {e}")
                print(f"   Falling back to individual processing...")
                for text in batch:
                    try:
                        embedding = self.embedding_model.embed_text(text)
                        all_embeddings.append(embedding.tolist())
                    except Exception as e2:
                        print(f"    Failed to embed text: {e2}")
                        all_embeddings.append([0.0] * self.dim)

        return all_embeddings

    def _store_in_lancedb(self, data: List[Dict[str, Any]], force_refresh: bool = False) -> None:
        """
        Store chunks and embeddings in LanceDB.

        Args:
            data: List of data dictionaries with embeddings
            force_refresh: Drop and recreate table if it exists
        """
        # Define schema
        schema = pa.schema([
            pa.field("chunk_id", pa.string()),
            pa.field("rule_id", pa.string()),
            pa.field("chunk_index", pa.int32()),
            pa.field("total_chunks", pa.int32()),
            pa.field("content", pa.string()),
            pa.field("original_data_json", pa.string()),
            pa.field("vector", pa.list_(pa.float32(), self.dim))
        ])

        # Drop and recreate if requested
        if force_refresh and self.collection_name in self.db.table_names():
            print(f"   Dropping existing collection '{self.collection_name}'...")
            self.db.drop_table(self.collection_name)

        # Create or update table
        if self.collection_name not in self.db.table_names():
            print(f"   Creating new collection '{self.collection_name}'...")
            collection = self.db.create_table(self.collection_name, schema=schema)
        else:
            collection = self.db[self.collection_name]

        # Add data
        collection.add(data)
        print(f"    Added {len(data)} chunks to LanceDB")

        # Create index for faster search
        if self.use_hnsw:
            print("    Building HNSW index...")
            try:
                collection.create_index(
                    metric="cosine",
                    index_type="IVF_HNSW_SQ",
                )
                print("    HNSW index created")
            except Exception as e:
                print(f"     Could not create HNSW index: {e}")

    # ==================== Similarity Search ====================

    def search_rules_by_feature(self, feature_query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for business rules matching a feature description using similarity search.
        Uses np.dot for cosine similarity calculation.

        Args:
            feature_query: Natural language description of the feature
            top_k: Number of top results to return

        Returns:
            List of matching rules with similarity scores
        """
        if not self._embeddings_initialized:
            print("  Embeddings not initialized. Call initialize_embeddings() first.")
            return []

        print(f"\n Searching for rules matching: '{feature_query}'")

        # Generate embedding for the query
        query_embedding = self.embedding_model.embed_text(feature_query)
        query_embedding = np.array(query_embedding)

        # Get all chunks from LanceDB and calculate similarities
        collection = self.db[self.collection_name]
        all_results = collection.search(query_embedding).limit(top_k * 5).to_list()  # Get more results to account for chunks

        # Parse results and calculate np.dot-based cosine similarity
        search_results = []
        rules_dict = self.load_rules_json()

        seen_rule_ids = set()
        similarity_scores = {}  # Track best similarity for each rule_id

        for result in all_results:
            rule_id = result["rule_id"]

            # Skip if we've already found this rule with a good score
            if rule_id in seen_rule_ids:
                continue

            # Calculate cosine similarity using np.dot
            rule_vector = np.array(result["vector"])
            similarity = np.dot(query_embedding, rule_vector) / (
                np.linalg.norm(query_embedding) * np.linalg.norm(rule_vector)
            )

            if rule_id not in similarity_scores or similarity > similarity_scores[rule_id]:
                similarity_scores[rule_id] = similarity
                seen_rule_ids.add(rule_id)

        # Sort by similarity score and return top_k
        sorted_results = sorted(similarity_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]

        for rule_id, similarity_score in sorted_results:
            if rule_id in rules_dict:
                search_results.append({
                    "rule_id": rule_id,
                    "rule_data": rules_dict[rule_id],
                    "similarity_score": float(similarity_score)
                })

        print(f" Found {len(search_results)} matching rules")

        return search_results

    # ==================== LLM Formatting ====================

    def format_with_llm(
            self,
            rules: List[Dict[str, Any]],
            template_type: str = "rules",
            use_prompt: bool = True
    ) -> Dict[str, Any]:
        """
        Format rules using LLM based on prompt and template.

        Args:
            rules: List of rule dictionaries (from search results)
            template_type: Type of template to use ('rules' or other custom types)
            use_prompt: Whether to use a prompt for LLM instructions

        Returns:
            Formatted output as dictionary
        """
        print(f"\nFormatting {len(rules)} rules with LLM...")

        # Load prompt and template
        prompt = self.load_prompt() if use_prompt else ""
        template = self.load_template()

        if not prompt and not template:
            print("  No prompt or template available, returning raw rules")
            return {
                "status": "no_templates",
                "rules_count": len(rules),
                "rules": rules
            }

        # Prepare rules data for LLM
        rules_text = self._serialize_rules_for_llm(rules)

        # Build LLM message
        messages = []

        if prompt:
            messages.append({
                "role": "system",
                "content": prompt
            })

        if template:
            user_message = f"""
Please format the following business rules according to this template:

Template:
{template}

Business Rules:
{rules_text}

Provide the formatted output:
"""
        else:
            user_message = f"""
Please review and format the following business rules:

{rules_text}
"""

        messages.append({
            "role": "user",
            "content": user_message
        })

        try:
            # Call LLM
            response = self.llm_model.create_completion(
                messages=messages,
                max_tokens=20000,
                temperature=0.7
            )

            result = response
            # {
            #     "status": "success",
            #     "original_rules_count": len(rules),
            #     "prompt_used": bool(prompt),
            #     "template_used": bool(template),
            #     "formatted_output": response,
            #     "rules_data": rules
            # }

            # Save results
            # self._save_results(result)

            print(" LLM formatting completed")
            return result

        except Exception as e:
            print(f" Error during LLM formatting: {e}")
            return {
                "status": "error",
                "error_message": str(e),
                "rules_count": len(rules),
                "rules": rules
            }

    def _serialize_rules_for_llm(self, rules: List[Dict[str, Any]]) -> str:
        """Serialize rules into readable format for LLM."""
        output = []

        for i, rule in enumerate(rules, 1):
            rule_id = rule.get("rule_id", "N/A")
            rule_data = rule.get("rule_data", {})
            similarity = rule.get("similarity_score", 0)

            output.append(f"""
--- Rule {i} ---
Rule ID: {rule_id}
Similarity Score: {similarity:.3f}
Name: {rule_data.get('name', 'N/A')}
Description: {rule_data.get('description', 'N/A')}
Validation Logic: {rule_data.get('validation_logic', 'N/A')}
Source File: {rule_data.get('source_file', 'N/A')}
""")

        return "\n".join(output)

    def _save_results(self, result: str) -> None:
        """Save formatting results to file."""
        try:
            path = self.formatted_results_path.removesuffix(".json")+time.strftime("_%Y%m%d_%H%M%S")+".md"
            with open(path, 'w', encoding='utf-8') as f:
                f.write(result)
            print(f"   Saved results to: {path}")
        except Exception as e:
            print(f"     Could not save results: {e}")

    def _save_formatting_results(self, result: Dict[str, Any]) -> None:
        """Save formatting results to file."""
        try:
            path = self.formatted_results_path.removesuffix(".json")+time.strftime("_%Y%m%d_%H%M%S")+".json"
            with open(path, 'w', encoding='utf-8') as f:
                # Remove rules_data for cleaner JSON output
                save_result = {k: v for k, v in result.items() if k != 'rules_data'}
                json.dump(save_result, f, indent=2, ensure_ascii=False)
            print(f"   Saved results to: {path}")
        except Exception as e:
            print(f"     Could not save results: {e}")

    def save_search_results(self, results: List[Dict[str, Any]]) -> None:
        """Save search results to file."""
        try:
            path = self.search_results_path.removesuffix(".json")+time.strftime("_%Y%m%d_%H%M%S")+".json"
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False, default=str)
            print(f"   Saved search results to: {path}")
        except Exception as e:
            print(f"Could not save search results: {e}")


if __name__ == "__main__":
    # Example usage
    print("RulesExtractor - Business Rules Extraction and Search\n")

    rules_prompt = os.getenv("PATH_TO_BUSINESS_RULES_PROMPT")
    rules_template = os.getenv("PATH_TO_BUSINESS_RULES_TEMPLATE")


    # Initialize extractor
    extractor = RulesExtractor(
        rules_json_path="business_rules_output/all_business_rules.json",
        collection_name="business_rules_embeddings",
        lancedb_path="./lancedb_store",
        output_dir="business_rules_output",
        prompt_path=rules_prompt,
        template_path=rules_template,
    )

    # Initialize embeddings
    print("Initializing embeddings...")
    chunk_count = extractor.initialize_embeddings(force_refresh=False)
    print(f"   Created {chunk_count} chunks\n")

    # Perform searches
    queries = [
        "Logout"
    ]

    for query in queries:
        print(f"Searching for: {query}")
        results = extractor.search_rules_by_feature(query, top_k=100)
        extractor.save_search_results(results)

        if results:
            print(f"Formatting results with LLM...")
            formatted = extractor.format_with_llm(results)
            # print(f"   Status: {formatted.get('status')}")
        print()