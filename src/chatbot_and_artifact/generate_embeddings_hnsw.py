"""
Vector DB (HNSW) Collection Name for MSS_Banking_application - functional_doc_embeddings
Vector DB (HNSW) Collection Name for MSS_Budget_application - budget_app_embeddings
Vector DB (LSH) Collection Name for MSS_Banking_application - banking_app_lsh_embeddings

To run :- python generate_embeddings_hnsw.py --collection_name functional_doc_embeddings
"""

import os
import json
import argparse
from dotenv import load_dotenv
import lancedb
import pyarrow as pa

from src.chatbot_and_artifact.cleaner import find_analysis_files, FileProcessor
from src.chatbot_and_artifact.AzureEmbeddingModel import AzureEmbeddingModel


# ----------------------------
# Load environment variables
# ----------------------------
load_dotenv()

# ----------------------------
# Parse command-line arguments
# ----------------------------
parser = argparse.ArgumentParser(description="Generate embeddings and insert into LanceDB.")
parser.add_argument(
    "--collection_name",
    type=str,
    default="budget_app_embeddings",
    help="Name of the LanceDB collection/table"
)
parser.add_argument(
    "--chunk_size",
    type=int,
    default=7000,
    help="Maximum characters per chunk (default: 8000)"
)
parser.add_argument(
    "--max_tokens",
    type=int,
    default=7000,
    help="Maximum tokens per chunk for embedding model (default: 7000, model max is 8192)"
)
args = parser.parse_args()
COLLECTION_NAME = args.collection_name
CHUNK_SIZE = args.chunk_size
MAX_TOKENS = args.max_tokens
PATH = os.getenv('PATH_TO_DOCS')
print(f"Using collection name: {COLLECTION_NAME}")
print(f"Chunk size: {CHUNK_SIZE} characters")
print(f"Max tokens: {MAX_TOKENS} tokens")

# ----------------------------
# Configuration
# ----------------------------
LANCEDB_PATH = "./lancedb_store"
USE_HNSW = True

# Keys that should be included in every chunk
BASE_KEYS = os.getenv('COMMON_KEYS').split(',')
print(f"BASE_KEYS: {BASE_KEYS}")

# Keys that should be chunked separately (one per chunk group)
SECTION_KEYS = os.getenv('CHUNKED_KEYS').split(',')
# ----------------------------
# Initialize Jina Embedding Model
# ----------------------------
print("🔹 Initializing Embedding Model...")
embedding_model = AzureEmbeddingModel()
DIM = embedding_model.get_dim()
print(f"✅ Model initialized with dimension: {DIM}")

# ----------------------------
# Load summaries
# ----------------------------

summaries = find_analysis_files(
    PATH,
    False
)

print(type(summaries))

if len(summaries) == 0:
    raise ValueError("No valid summaries found in the summaries directory!")

print(f"Loaded {len(summaries)} summaries for processing.")


# ----------------------------
# Token counting utility
# ----------------------------
def estimate_tokens(text):
    """
    Estimate token count. Uses a simple heuristic: 1 token ≈ 4 characters.
    For more accuracy, you could use tiktoken library.
    """
    return len(text) // 4


def chunk_by_tokens(text, max_tokens=MAX_TOKENS):
    """
    Split text into chunks based on token limit.
    Uses character-based approximation for token count.
    """
    estimated_tokens = estimate_tokens(text)

    if estimated_tokens <= max_tokens:
        return [text]

    # Calculate approximate character limit from token limit
    char_limit = max_tokens * 4
    chunks = []

    for i in range(0, len(text), char_limit):
        chunk = text[i:i + char_limit]
        chunks.append(chunk)

    return chunks


# ----------------------------
# JSON-aware text chunking
# ----------------------------
def chunk_large_text(text, chunk_size=CHUNK_SIZE):
    """Split a large text into smaller chunks if it exceeds chunk_size."""
    if len(text) <= chunk_size:
        return [text]

    chunks = []
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


def smart_split_section_value(section_value, base_info, section_key, max_tokens):
    """
    Intelligently split a section value (list or dict) into smaller chunks
    that fit within token limits while keeping base_info intact.

    Returns list of chunk dictionaries.
    """
    chunks = []
    base_json = json.dumps(base_info, indent=2)
    base_tokens = estimate_tokens(base_json)
    available_tokens = max_tokens - base_tokens - 500  # Reserve 500 for structure

    if available_tokens <= 0:
        print(f"   ⚠️  Base info too large, falling back to minimal chunks")
        return None  # Signal to use minimal chunking

    if isinstance(section_value, list):
        # Split list into sub-lists that fit within token limit
        current_batch = []
        current_tokens = 0

        for item in section_value:
            item_json = json.dumps(item, indent=2)
            item_tokens = estimate_tokens(item_json)

            # If single item exceeds limit, it needs its own chunk(s)
            if item_tokens > available_tokens:
                # Save current batch if it has items
                if current_batch:
                    chunk_dict = base_info.copy()
                    chunk_dict[section_key] = current_batch
                    chunks.append(chunk_dict)
                    current_batch = []
                    current_tokens = 0

                # Handle oversized item
                if isinstance(item, dict):
                    # Recursively split the dict
                    sub_chunks = smart_split_section_value(item, base_info, section_key, max_tokens)
                    if sub_chunks:
                        chunks.extend(sub_chunks)
                    else:
                        # Fall back to string chunking
                        chunk_dict = base_info.copy()
                        chunk_dict[section_key] = [item_json]
                        chunks.append(chunk_dict)
                else:
                    # Split as string
                    item_str_chunks = chunk_by_tokens(item_json, available_tokens)
                    for str_chunk in item_str_chunks:
                        chunk_dict = base_info.copy()
                        chunk_dict[f"{section_key}_fragment"] = str_chunk
                        chunks.append(chunk_dict)

            # Check if adding this item would exceed limit
            elif current_tokens + item_tokens > available_tokens:
                # Save current batch and start new one
                chunk_dict = base_info.copy()
                chunk_dict[section_key] = current_batch
                chunks.append(chunk_dict)
                current_batch = [item]
                current_tokens = item_tokens
            else:
                # Add to current batch
                current_batch.append(item)
                current_tokens += item_tokens

        # Don't forget the last batch
        if current_batch:
            chunk_dict = base_info.copy()
            chunk_dict[section_key] = current_batch
            chunks.append(chunk_dict)

    elif isinstance(section_value, dict):
        # Split dict into sub-dicts that fit within token limit
        current_batch = {}
        current_tokens = 0

        for key, value in section_value.items():
            value_json = json.dumps({key: value}, indent=2)
            value_tokens = estimate_tokens(value_json)

            # If single key-value pair exceeds limit
            if value_tokens > available_tokens:
                # Save current batch if it has items
                if current_batch:
                    chunk_dict = base_info.copy()
                    chunk_dict[section_key] = current_batch
                    chunks.append(chunk_dict)
                    current_batch = {}
                    current_tokens = 0

                # Handle oversized value
                if isinstance(value, list):
                    # Split the list
                    sub_chunks = smart_split_section_value(value, base_info, section_key, max_tokens)
                    if sub_chunks:
                        # Wrap list chunks with the key
                        for sub_chunk in sub_chunks:
                            if section_key in sub_chunk:
                                sub_chunk[section_key] = {key: sub_chunk[section_key]}
                        chunks.extend(sub_chunks)
                    else:
                        chunk_dict = base_info.copy()
                        chunk_dict[section_key] = {key: value}
                        chunks.append(chunk_dict)
                elif isinstance(value, dict):
                    # Recursively split nested dict
                    sub_chunks = smart_split_section_value(value, base_info, f"{section_key}.{key}", max_tokens)
                    if sub_chunks:
                        chunks.extend(sub_chunks)
                    else:
                        chunk_dict = base_info.copy()
                        chunk_dict[section_key] = {key: value}
                        chunks.append(chunk_dict)
                else:
                    # Split value as string
                    value_str = json.dumps(value, indent=2)
                    value_str_chunks = chunk_by_tokens(value_str, available_tokens)
                    for str_chunk in value_str_chunks:
                        chunk_dict = base_info.copy()
                        chunk_dict[section_key] = {f"{key}_fragment": str_chunk}
                        chunks.append(chunk_dict)

            # Check if adding this key-value would exceed limit
            elif current_tokens + value_tokens > available_tokens:
                # Save current batch and start new one
                chunk_dict = base_info.copy()
                chunk_dict[section_key] = current_batch
                chunks.append(chunk_dict)
                current_batch = {key: value}
                current_tokens = value_tokens
            else:
                # Add to current batch
                current_batch[key] = value
                current_tokens += value_tokens

        # Don't forget the last batch
        if current_batch:
            chunk_dict = base_info.copy()
            chunk_dict[section_key] = current_batch
            chunks.append(chunk_dict)

    else:
        # Scalar value - shouldn't happen but handle it
        chunk_dict = base_info.copy()
        chunk_dict[section_key] = section_value
        chunks.append(chunk_dict)

    return chunks


def create_json_chunks(summary_dict):
    """
    Create chunks from a JSON dictionary where each chunk contains:
    - base_path, files, features (BASE_KEYS)
    - ONE key from SECTION_KEYS

    Returns list of JSON strings (chunks).
    Uses both character-based and token-based limits.
    """
    chunks = []

    # Decide base and section keys per-file type (endpoints/pages) or fall back to env keys
    if 'endpoints' in summary_dict:
        base_keys_local = ['application', 'generation_date', 'total_endpoints']
        section_keys_local = ['endpoints']
    elif 'pages' in summary_dict:
        base_keys_local = ['application', 'generation_date', 'total_pages']
        section_keys_local = ['pages']
    else:
        base_keys_local = BASE_KEYS
        section_keys_local = SECTION_KEYS

    # Check if this JSON has the expected structure
    has_base_keys = any(key in summary_dict for key in base_keys_local)
    has_section_keys = any(key in summary_dict for key in section_keys_local)

    # If JSON doesn't match expected structure, use generic token-aware chunking
    if not has_base_keys and not has_section_keys:
        print(f"   ℹ️  JSON doesn't have expected keys, using generic chunking...")
        full_json = json.dumps(summary_dict, indent=2)
        full_tokens = estimate_tokens(full_json)

        if full_tokens > MAX_TOKENS:
            print(f"   ⚠️  Large JSON (~{full_tokens} tokens), splitting by tokens...")
            return chunk_by_tokens(full_json, MAX_TOKENS)
        elif len(full_json) > CHUNK_SIZE:
            return chunk_large_text(full_json, CHUNK_SIZE)
        else:
            return [full_json]

    # Extract base information
    base_info = {}
    for key in base_keys_local:
        if key in summary_dict:
            base_info[key] = summary_dict[key]

    base_json = json.dumps(base_info, indent=2)
    base_tokens = estimate_tokens(base_json)

    # Create chunks for each section key
    for section_key in section_keys_local:
        if section_key in summary_dict:
            section_value = summary_dict[section_key]

            # If section value is a list, treat each singular item as its own section chunk
            if isinstance(section_value, list):
                for item in section_value:
                    chunk_dict = base_info.copy()
                    chunk_dict[section_key] = item
                    chunk_json = json.dumps(chunk_dict, indent=2)
                    chunk_tokens = estimate_tokens(chunk_json)

                    if chunk_tokens > MAX_TOKENS:
                        # Try to smart-split the item if it's a dict or list
                        if isinstance(item, (list, dict)):
                            smart_chunks = smart_split_section_value(item, base_info, section_key, MAX_TOKENS)
                            if smart_chunks:
                                for smart_chunk in smart_chunks:
                                    smart_chunk_json = json.dumps(smart_chunk, indent=2)
                                    if estimate_tokens(smart_chunk_json) > MAX_TOKENS:
                                        emergency_chunks = chunk_by_tokens(smart_chunk_json, MAX_TOKENS)
                                        chunks.extend(emergency_chunks)
                                    else:
                                        chunks.append(smart_chunk_json)
                                continue

                        # Fallback to character/token splitting of the JSON string
                        emergency_chunks = chunk_by_tokens(chunk_json, MAX_TOKENS)
                        chunks.extend(emergency_chunks)
                        continue

                    # Secondary check: character length
                    if len(chunk_json) > CHUNK_SIZE:
                        sub_chunks = chunk_large_text(chunk_json, CHUNK_SIZE)
                        chunks.extend(sub_chunks)
                    else:
                        chunks.append(chunk_json)

            else:
                # Single dict/scalar section (existing logic)
                chunk_dict = base_info.copy()
                chunk_dict[section_key] = section_value
                chunk_json = json.dumps(chunk_dict, indent=2)
                chunk_tokens = estimate_tokens(chunk_json)

                # Check if chunk exceeds token limit
                if chunk_tokens > MAX_TOKENS:
                    print(f"⚠️  Warning: Chunk with key '{section_key}' has ~{chunk_tokens} tokens, smart splitting...")

                    # Try smart splitting based on value type (list or dict)
                    if isinstance(section_value, (list, dict)):
                        smart_chunks = smart_split_section_value(section_value, base_info, section_key, MAX_TOKENS)

                        if smart_chunks:
                            # Convert to JSON strings
                            for smart_chunk in smart_chunks:
                                smart_chunk_json = json.dumps(smart_chunk, indent=2)
                                smart_chunk_tokens = estimate_tokens(smart_chunk_json)

                                # Double-check token limit
                                if smart_chunk_tokens > MAX_TOKENS:
                                    print(f"   ⚠️  Smart chunk still too large (~{smart_chunk_tokens} tokens), emergency split...")
                                    emergency_chunks = chunk_by_tokens(smart_chunk_json, MAX_TOKENS)
                                    chunks.extend(emergency_chunks)
                                else:
                                    chunks.append(smart_chunk_json)
                            continue  # Move to next section key

                    # Fallback: If smart splitting didn't work or value is not list/dict
                    print(f"   Falling back to aggressive splitting for '{section_key}'...")

                    # If base_info itself is too large
                    if base_tokens > MAX_TOKENS * 0.5:
                        print(f"   Base info is large (~{base_tokens} tokens), creating minimal chunks...")
                        section_json = json.dumps(section_value, indent=2)
                        section_chunks = chunk_by_tokens(section_json, MAX_TOKENS - 500)

                        for i, section_chunk in enumerate(section_chunks):
                            minimal_chunk = {
                                "base_path": base_info.get("base_path", ""),
                                f"{section_key}_part": i + 1,
                                f"{section_key}_content": section_chunk
                            }
                            chunks.append(json.dumps(minimal_chunk, indent=2))
                    else:
                        # Split the section content while keeping base info
                        section_json = json.dumps(section_value, indent=2)
                        section_chunks = chunk_by_tokens(section_json, MAX_TOKENS - base_tokens - 200)

                        for i, section_chunk in enumerate(section_chunks):
                            split_chunk_dict = base_info.copy()
                            split_chunk_dict[f"{section_key}_part_{i+1}"] = section_chunk
                            chunks.append(json.dumps(split_chunk_dict, indent=2))

    # If no section keys were found but we have base info, return it as one chunk
    if not chunks and base_info:
        chunk_json = json.dumps(base_info, indent=2)
        if estimate_tokens(chunk_json) > MAX_TOKENS:
            chunks.extend(chunk_by_tokens(chunk_json, MAX_TOKENS))
        else:
            chunks.append(chunk_json)

    # If still no chunks (edge case: has section keys but they're all empty/missing)
    if not chunks:
        full_json = json.dumps(summary_dict, indent=2)
        full_tokens = estimate_tokens(full_json)
        if full_tokens > MAX_TOKENS:
            chunks.extend(chunk_by_tokens(full_json, MAX_TOKENS))
        else:
            chunks.append(full_json)

    return chunks


def prepare_chunks_with_metadata(summaries):
    """
    Prepare chunks from summaries using JSON-aware chunking.
    Returns list of (file_id, chunk_text, original_file_idx) tuples.
    """
    chunks_with_metadata = []

    print("🔹 Creating JSON-aware chunks...")
    for file_idx, summary in enumerate(summaries):
        # Convert to dict if needed
        if isinstance(summary, str):
            try:
                summary_dict = json.loads(summary)
            except json.JSONDecodeError:
                print(f"⚠️  Warning: Could not parse JSON for file {file_idx}, treating as plain text")
                summary_dict = {"content": summary}
        elif isinstance(summary, dict):
            summary_dict = summary
        else:
            summary_dict = {"content": str(summary)}

        # Create JSON-aware chunks
        chunks = create_json_chunks(summary_dict)

        # Add each chunk with file reference
        for chunk_idx, chunk in enumerate(chunks):
            file_id = f"file_{file_idx}_chunk_{chunk_idx}"

            # Final safety check: ensure chunk doesn't exceed token limit
            chunk_tokens = estimate_tokens(chunk)
            if chunk_tokens > MAX_TOKENS:
                print(f"⚠️  Warning: Chunk {file_id} still has ~{chunk_tokens} tokens after splitting, emergency split...")
                emergency_chunks = chunk_by_tokens(chunk, MAX_TOKENS)
                for emerg_idx, emerg_chunk in enumerate(emergency_chunks):
                    emerg_file_id = f"file_{file_idx}_chunk_{chunk_idx}_emergency_{emerg_idx}"
                    chunks_with_metadata.append((emerg_file_id, emerg_chunk, file_idx))
            else:
                chunks_with_metadata.append((file_id, chunk, file_idx))

        if (file_idx + 1) % 100 == 0:
            print(f"   Processed {file_idx + 1}/{len(summaries)} files...")

    print(f"✅ Created {len(chunks_with_metadata)} chunks from {len(summaries)} files")

    # Verify token counts
    max_chunk_tokens = max(estimate_tokens(chunk[1]) for chunk in chunks_with_metadata)
    print(f"   Max estimated tokens in any chunk: ~{max_chunk_tokens}")

    return chunks_with_metadata


# ----------------------------
# Prepare chunks
# ----------------------------
chunks_with_metadata = prepare_chunks_with_metadata(summaries)


# ----------------------------
# Generate embeddings using JinaEmbeddingModel
# ----------------------------
def get_embeddings_batch(text_list, batch_size=100):
    """Generate embeddings in batches for efficiency."""
    all_embeddings = []

    # Process in batches
    print("🔹 Generating embeddings in batches...")
    for i in range(0, len(text_list), batch_size):
        batch = text_list[i:i + batch_size]
        batch_num = i//batch_size + 1
        total_batches = (len(text_list)-1)//batch_size + 1
        print(f"   Processing batch {batch_num}/{total_batches}...")

        try:
            # Use embed_texts for batch processing
            batch_embeddings = embedding_model.embed_texts(batch)
            all_embeddings.extend(batch_embeddings.tolist())
        except Exception as e:
            print(f"❌ Error in batch {batch_num}: {e}")
            # Fall back to individual processing for this batch
            print(f"   Falling back to individual processing for batch {batch_num}...")
            for text in batch:
                try:
                    embedding = embedding_model.embed_text(text)
                    all_embeddings.append(embedding.tolist())
                except Exception as e2:
                    print(f"   ❌ Failed to embed text (estimated tokens: ~{estimate_tokens(text)}): {e2}")
                    # Add zero vector as placeholder
                    all_embeddings.append([0.0] * DIM)

    return all_embeddings


print("🔹 Generating embeddings using the Embedding Model...")
# Extract just the text chunks for embedding
chunk_texts = [chunk_text for _, chunk_text, _ in chunks_with_metadata]
embeddings = get_embeddings_batch(chunk_texts, batch_size=50)
print(f"✅ Generated {len(embeddings)} embeddings with dimension {len(embeddings[0])}")


# ----------------------------
# Connect to LanceDB
# ----------------------------
db = lancedb.connect(LANCEDB_PATH)

# Define schema with proper dimension
schema = pa.schema([
    pa.field("file_id", pa.string()),
    pa.field("original_file_idx", pa.int32()),
    pa.field("chunk_text", pa.string()),
    pa.field("vector", pa.list_(pa.float32(), DIM))
])

def reset_table(db, name, schema):
    """Drop and recreate table if it exists."""
    if name in db.table_names():
        print(f"Table '{name}' exists. Dropping and recreating...")
        db.drop_table(name)
    return db.create_table(name, schema=schema)


# ----------------------------
# Insert data
# ----------------------------
data = [
    {
        "file_id": chunks_with_metadata[i][0],
        "original_file_idx": chunks_with_metadata[i][2],
        "chunk_text": chunks_with_metadata[i][1],
        "vector": embeddings[i]
    }
    for i in range(len(chunks_with_metadata))
]

collection = reset_table(db, COLLECTION_NAME, schema)
collection.add(data)
print(f"✅ {len(data)} embeddings inserted into LanceDB collection '{COLLECTION_NAME}'.")

# ----------------------------
# Optional: Create HNSW index
# ----------------------------
if USE_HNSW:
    print("🔍 Building HNSW vector index for embeddings...")
    collection.create_index(
        metric="cosine",
        index_type="IVF_HNSW_SQ",
    )
    print("✅ HNSW index created successfully in LanceDB.")

print(f"\n🎉 Process completed! Collection '{COLLECTION_NAME}' is ready to use.")