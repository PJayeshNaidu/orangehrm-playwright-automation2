"""
StopwordRemover: Efficient text reduction for large prompts.

Provides utilities to reduce prompt/text size by removing common stopwords
and reducing redundancy while preserving critical information.
"""

import re
from typing import List, Set, Dict, Optional
from collections import Counter


class SimpleStopwordRemover:
    """
    Fast text reduction using simple stopword removal and deduplication.
    Designed for reducing large prompts quickly without API calls.
    """

    def __init__(self):
        """Initialize the stopword remover."""
        # Common English stopwords to remove
        self.stopwords: Set[str] = {
            'a', 'about', 'above', 'after', 'again', 'against', 'all', 'am', 'an',
            'and', 'any', 'are', 'as', 'at', 'be', 'because', 'been', 'before',
            'being', 'below', 'between', 'both', 'by', 'can', 'could', 'did', 'do',
            'does', 'doing', 'down', 'during', 'each', 'few', 'for', 'from',
            'further', 'had', 'has', 'have', 'having', 'he', 'her', 'here', 'hers',
            'herself', 'him', 'himself', 'his', 'how', 'i', 'if', 'in', 'into',
            'is', 'it', 'its', 'itself', 'just', 'me', 'might', 'more', 'most',
            'my', 'myself', 'of', 'off', 'on', 'once', 'only', 'or', 'other',
            'our', 'ours', 'ourselves', 'out', 'over', 'own', 'same', 'she',
            'should', 'so', 'some', 'such', 'than', 'that', 'the', 'their',
            'theirs', 'them', 'themselves', 'then', 'there', 'these', 'they',
            'this', 'those', 'through', 'to', 'too', 'under', 'until', 'up',
            'very', 'was', 'we', 'were', 'what', 'when', 'where', 'which',
            'while', 'who', 'whom', 'why', 'will', 'with', 'would', 'you',
            'your', 'yours', 'yourself', 'yourselves', 'it\'s', 'that\'s',
            'there\'s', 'they\'re', 'don\'t', 'won\'t', 'can\'t', 'isn\'t'
        }

        # Important words to preserve (negations, modifiers)
        self.preserve_words: Set[str] = {
            'not', 'no', 'nor', 'none', 'never', 'neither', 'nobody', 'nothing',
            'nowhere', 'but', 'however', 'yet', 'still', 'always', 'all', 'every',
            'any', 'much', 'many', 'few', 'less', 'more', 'most', 'must', 'should',
            'shall', 'may', 'might', 'can', 'could', 'would', 'will', 'only',
            'even', 'also', 'as', 'because', 'since', 'if', 'unless', 'until',
            'while', 'when', 'where', 'why', 'how', 'just', 'then', 'now'
        }

        # Remove preserved words from stopwords set
        self.stopwords = self.stopwords - self.preserve_words

    def is_file_path(self, token: str) -> bool:
        """Check if token looks like a file path."""
        path_patterns = [
            r'[a-zA-Z]:\\',  # Windows path
            r'^\./',  # Relative path
            r'^/',  # Unix absolute path
            r'~/',  # Home directory
            r'\.',  # Contains dot (likely file extension)
        ]

        file_extensions = [
            '.txt', '.py', '.js', '.json', '.xml', '.csv', '.md',
            '.html', '.css', '.java', '.cpp', '.c', '.h', '.sh',
            '.pdf', '.doc', '.docx', '.xlsx', '.zip', '.sql', '.rb',
            '.go', '.rs', '.ts', '.jsx', '.tsx'
        ]

        if any(token.lower().endswith(ext) for ext in file_extensions):
            return True

        if any(re.search(pattern, token) for pattern in path_patterns):
            return True

        return False

    def is_url(self, token: str) -> bool:
        """Check if token looks like a URL."""
        url_pattern = r'https?://|www\.|\.com|\.org|\.net|\.edu|\.gov'
        return bool(re.search(url_pattern, token.lower()))

    def is_critical_token(self, token: str) -> bool:
        """Check if token is critical (should be preserved)."""
        token_lower = token.lower()

        # Preserve file paths and URLs
        if self.is_file_path(token) or self.is_url(token):
            return True

        # Preserve capitalized words (likely proper nouns)
        if any(c.isupper() for c in token):
            return True

        # Preserve numbers and date patterns
        if re.search(r'\d', token):
            return True

        # Preserve preserved words
        if token_lower in self.preserve_words:
            return True

        return False

    def reduce_text(self, text: str, target_length: int = 2000, aggressive: bool = False) -> str:
        """
        Reduce text size by removing stopwords and deduplicating.

        Args:
            text: Input text to reduce
            target_length: Target character count (soft limit)
            aggressive: If True, remove more aggressively (more deduplication)

        Returns:
            Reduced text that tries to stay near target_length
        """
        if len(text) <= target_length:
            return text

        print(f"Reducing text from {len(text):,} chars to ~{target_length:,} chars...")

        # Phase 1: Remove stopwords
        tokens = re.findall(r'\b[\w\-\'./\\:]+\b|\S+', text)
        filtered_tokens = []

        for token in tokens:
            token_lower = token.lower()

            # Keep critical tokens
            if self.is_critical_token(token):
                filtered_tokens.append(token)
            # Remove stopwords
            elif token_lower not in self.stopwords:
                filtered_tokens.append(token)

        result = ' '.join(filtered_tokens)

        # Phase 2: If still too long, deduplicate and compress
        if len(result) > target_length:
            if aggressive:
                # Aggressive: Remove duplicate consecutive words
                tokens = result.split()
                deduped = [tokens[0]] if tokens else []

                for token in tokens[1:]:
                    if token != deduped[-1]:  # Only add if different from last
                        deduped.append(token)

                result = ' '.join(deduped)

            # Phase 3: If still too long, truncate
            if len(result) > target_length:
                result = result[:target_length].rsplit(' ', 1)[0] + '...'

        compression_ratio = (1 - len(result) / len(text)) * 100
        print(f"Reduced to {len(result):,} chars ({compression_ratio:.1f}% reduction)")

        return result

    def reduce_prompt_sections(self, prompt: str, max_tokens: int = 2500) -> str:
        """
        Reduce a structured prompt by compressing each section independently.

        Args:
            prompt: Full prompt text with sections (delimited by ## or ###)
            max_tokens: Approximate token limit for the prompt (1 token ≈ 4 chars)

        Returns:
            Reduced prompt with all sections compressed
        """
        target_chars = max_tokens * 4  # Rough estimate: 1 token ≈ 4 chars
        current_length = len(prompt)

        if current_length <= target_chars:
            return prompt

        print(f"Compressing prompt: {current_length:,} chars / {target_chars:,} target chars")

        # Split into sections (### or ## headers)
        sections = re.split(r'(#{2,3} .+?\n)', prompt)

        reduced_sections = []
        total_length = 0

        for i, section in enumerate(sections):
            # Headers and empty sections are preserved
            if section.startswith('#') or not section.strip():
                reduced_sections.append(section)
                total_length += len(section)
            else:
                # Content sections get reduced
                remaining_budget = target_chars - total_length - 500  # 500 char buffer
                section_target = max(200, remaining_budget // max(1, len(sections) - i - 1))

                reduced = self.reduce_text(section, target_length=section_target, aggressive=True)
                reduced_sections.append(reduced)
                total_length += len(reduced)

        result = ''.join(reduced_sections)
        compression_ratio = (1 - len(result) / len(prompt)) * 100
        print(f"Prompt compressed: {len(result):,} chars ({compression_ratio:.1f}% reduction)")

        return result


class PromptCompressor:
    """
    Advanced prompt compression that maintains semantic meaning while reducing size.
    """

    def __init__(self):
        """Initialize the compressor."""
        self.stopword_remover = SimpleStopwordRemover()
        self.common_phrases: Dict[str, str] = {
            'the following': 'the',
            'for example': 'e.g.',
            'that is': 'i.e.',
            'and so on': 'etc.',
            'in order to': 'to',
            'in addition to': 'plus',
            'as a result': 'thus',
            'at the same time': 'meanwhile',
            'on the other hand': 'however',
            'in general': 'generally',
        }

    def compress_phrases(self, text: str) -> str:
        """Replace verbose phrases with shorter equivalents."""
        result = text
        for verbose, short in self.common_phrases.items():
            result = re.sub(rf'\b{re.escape(verbose)}\b', short, result, flags=re.IGNORECASE)
        return result

    def remove_redundant_sections(self, text: str) -> str:
        """Remove redundant or example content."""
        # Remove "Do NOT include:" sections and long disclaimers
        text = re.sub(
            r'Do\s+NOT\s+include:.*?(?=\n\n|\n###|$)',
            '',
            text,
            flags=re.IGNORECASE | re.DOTALL
        )

        # Remove overly long directive blocks (keep first 200 chars)
        lines = text.split('\n')
        compressed_lines = []

        for line in lines:
            if len(line) > 150 and line.endswith(':'):
                # This is likely a long instruction header - keep it
                compressed_lines.append(line)
            else:
                compressed_lines.append(line)

        return '\n'.join(compressed_lines)

    def compress(self, prompt: str, target_tokens: int = 2500, aggressive: bool = True) -> str:
        """
        Compress prompt to fit within token limit.

        Args:
            prompt: Input prompt text
            target_tokens: Target token count
            aggressive: If True, apply all compression techniques

        Returns:
            Compressed prompt
        """
        result = prompt

        # Step 1: Remove redundant sections
        if aggressive:
            result = self.remove_redundant_sections(result)

        # Step 2: Compress verbose phrases
        result = self.compress_phrases(result)

        # Step 3: Remove stopwords and deduplicate
        target_chars = target_tokens * 4
        result = self.stopword_remover.reduce_prompt_sections(
            result,
            max_tokens=target_tokens
        )

        return result


# Example usage
if __name__ == "__main__":
    # Initialize compressor
    compressor = PromptCompressor()

    # Example prompt that needs compression
    sample_prompt = """
CRITICAL OUTPUT REQUIREMENTS:
You must return ONLY the following two sections with NO additional text, explanations, or preamble:

1. SIMPLE FLOW SECTION:
Simple Flow:
[Step] -> [Step] -> [Step]

2. MERMAID DIAGRAM SECTION:
```mermaid
[Your mermaid flowchart code here]
```

Do NOT include:
- Any introductory text or explanations before the flow
- Any descriptions or commentary after the mermaid diagram
- Any section headers other than "Simple Flow:" and the mermaid code block
- Any additional formatting or text

Feature: Investment Management System
Role: Portfolio Manager

Pages Data:
The Portfolio Management module provides tools for creating, monitoring, and adjusting investment portfolios.
It includes features for asset allocation, rebalancing, performance tracking, and risk analysis.

Business Rules:
- Portfolio must maintain target allocation percentages
- Rebalancing must occur within specified tolerance bands
- Risk metrics must be monitored continuously
- All transactions must be audited and logged

Functionality Context:
The system handles portfolio creation, fund allocation, performance monitoring, and automated rebalancing.
It supports various asset classes including equities, bonds, and alternative investments.
"""

    print("\n" + "=" * 80)
    print("COMPRESSION EXAMPLE")
    print("=" * 80)
    print(f"\nOriginal length: {len(sample_prompt):,} characters")

    compressed = compressor.compress(sample_prompt, target_tokens=1500, aggressive=True)

    print(f"Compressed length: {len(compressed):,} characters")
    print(f"Compression ratio: {(1 - len(compressed) / len(sample_prompt)) * 100:.1f}%\n")
    print("Compressed prompt:\n")
    print(compressed)
                             # Wolfram Mathematica stopword list
                             #         self.stopwords: List[str] = [
                             #             'a', 'about', 'above', 'after', 'again', 'against', 'all', 'am', 'an',
                             #             'and', 'any', 'are', 'as', 'at', 'be', 'because', 'been', 'before',
                             #             'being', 'below', 'between', 'both', 'by', 'can', 'did', 'do', 'does',
                             #             'doing', 'down', 'during', 'each', 'few', 'for', 'from', 'further',
                             #             'had', 'has', 'have', 'having', 'he', 'her', 'here', 'hers', 'herself',
                             #             'him', 'himself', 'his', 'how', 'i', 'if', 'in', 'into', 'is', 'it',
                             #             'its', 'itself', 'just', 'me', 'might', 'more', 'most', 'my', 'myself',
                             #             'of', 'off', 'on', 'once', 'only', 'or', 'other', 'our', 'ours',
                             #             'ourselves', 'out', 'over', 'own', 'same', 'she', 'should', 'so',
                             #             'some', 'such', 'than', 'that', 'the', 'their', 'theirs', 'them',
                             #             'themselves', 'then', 'there', 'these', 'they', 'this', 'those',
                             #             'through', 'to', 'too', 'under', 'until', 'up', 'very', 'was', 'we',
                             #             'were', 'what', 'when', 'where', 'which', 'while', 'who', 'whom',
                             #             'why', 'will', 'with', 'would', 'you', 'your', 'yours', 'yourself',
                             #             'yourselves'
                             #         ]
                             # 
                             #         # Words to PRESERVE (negations and important modifiers)
                             #         self.preserve_words: Set[str] = {
                             #             'not', 'no', 'nor', 'none', 'never', 'neither', 'nobody', 'nothing',
                             #             'nowhere', 'but', 'however', 'yet', 'still', 'always', 'all', 'every',
                             #             'any', 'much', 'many', 'few', 'less', 'more', 'most'
                             #         }
                             # 
                             #         # Remove preserved words from stopwords
                             #         self.stopwords = [w for w in self.stopwords if w not in self.preserve_words]
                             # 
                             #         # Cache for embeddings
                             #         self.stopword_embeddings: np.ndarray = None
                             #         self.word_embedding_cache: Dict[str, np.ndarray] = {}
                             # 
                             #         # Initialize stopword embeddings
                             #         self._initialize_stopword_embeddings()
                             # 
                             #     def _initialize_stopword_embeddings(self):
                             #         """Pre-compute embeddings for all stopwords."""
                             #         print(f"Initializing stopword embeddings for {len(self.stopwords)} words...")
                             #         self.stopword_embeddings = self.embedding_model.embed_texts(self.stopwords)
                             #         print(f"Stopword embeddings shape: {self.stopword_embeddings.shape}")
                             # 
                             #     def cosine_similarity(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
                             #         """Compute cosine similarity between two vectors."""
                             #         return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
                             # 
                             #     def cosine_similarity_batch(self, vec: np.ndarray, matrix: np.ndarray) -> np.ndarray:
                             #         """Compute cosine similarity between a vector and a matrix of vectors."""
                             #         # Normalize the input vector
                             #         vec_norm = vec / np.linalg.norm(vec)
                             # 
                             #         # Normalize each row of the matrix
                             #         matrix_norms = np.linalg.norm(matrix, axis=1, keepdims=True)
                             #         matrix_normalized = matrix / matrix_norms
                             # 
                             #         # Compute dot products
                             #         similarities = np.dot(matrix_normalized, vec_norm)
                             #         return similarities
                             # 
                             #     def is_stopword_by_embedding(self, word: str) -> bool:
                             #         """
                             #         Determine if a word is a stopword using embedding similarity.
                             #         Uses caching for efficiency.
                             #         """
                             #         word_lower = word.lower()
                             # 
                             #         # Quick check: if it's in the preserve list, keep it
                             #         if word_lower in self.preserve_words:
                             #             return False
                             # 
                             #         # Check cache first
                             #         if word_lower in self.word_embedding_cache:
                             #             word_embedding = self.word_embedding_cache[word_lower]
                             #         else:
                             #             # Embed the word
                             #             word_embedding = self.embedding_model.embed_text(word_lower)
                             #             self.word_embedding_cache[word_lower] = word_embedding
                             # 
                             #         # Compute similarity with all stopwords
                             #         similarities = self.cosine_similarity_batch(word_embedding, self.stopword_embeddings)
                             # 
                             #         # If max similarity exceeds threshold, it's a stopword
                             #         max_similarity = np.max(similarities)
                             #         return max_similarity >= self.similarity_threshold
                             # 
                             #     def is_file_path(self, token: str) -> bool:
                             #         """Check if token looks like a file path."""
                             #         path_patterns = [
                             #             r'[a-zA-Z]:\\',  # Windows path
                             #             r'^\./',  # Relative path
                             #             r'^/',  # Unix absolute path
                             #             r'~/',  # Home directory
                             #         ]
                             # 
                             #         file_extensions = ['.txt', '.py', '.js', '.json', '.xml', '.csv', '.md',
                             #                            '.html', '.css', '.java', '.cpp', '.c', '.h', '.sh',
                             #                            '.pdf', '.doc', '.docx', '.xlsx', '.zip']
                             # 
                             #         if any(token.lower().endswith(ext) for ext in file_extensions):
                             #             return True
                             # 
                             #         if any(re.search(pattern, token) for pattern in path_patterns):
                             #             return True
                             # 
                             #         return False
                             # 
                             #     def is_url(self, token: str) -> bool:
                             #         """Check if token looks like a URL."""
                             #         url_pattern = r'https?://|www\.|\.com|\.org|\.net|\.edu'
                             #         return bool(re.search(url_pattern, token.lower()))
                             # 
                             #     def extract_unique_words(self, text: str, chunk_size: int = 100000) -> Set[str]:
                             #         """
                             #         Extract unique words from very large text efficiently.
                             #         Process in chunks to handle 10M+ word texts.
                             #         """
                             #         print(f"Extracting unique words from text of length {len(text)}...")
                             # 
                             #         # Remove most punctuation but preserve file paths
                             #         unique_words = set()
                             # 
                             #         # Process in chunks
                             #         text_length = len(text)
                             #         for i in range(0, text_length, chunk_size):
                             #             chunk = text[i:i + chunk_size]
                             # 
                             #             # Simple tokenization - split on whitespace and basic punctuation
                             #             # Keep hyphens and apostrophes
                             #             tokens = re.findall(r'\b[\w\-\'./\\:]+\b', chunk)
                             # 
                             #             for token in tokens:
                             #                 # Skip if it's a file path or URL
                             #                 if not (self.is_file_path(token) or self.is_url(token)):
                             #                     # Remove trailing/leading punctuation
                             #                     cleaned = re.sub(r'^[^\w]+|[^\w]+$', '', token)
                             #                     if cleaned:
                             #                         unique_words.add(cleaned.lower())
                             # 
                             #             if (i // chunk_size) % 10 == 0:
                             #                 print(f"  Processed {i:,} / {text_length:,} characters...")
                             # 
                             #         print(f"Found {len(unique_words)} unique words")
                             #         return unique_words
                             # 
                             #     def build_stopword_set_from_text(self, text: str, batch_size: int = 100) -> Set[str]:
                             #         """
                             #         Build a set of stopwords found in the text using embedding similarity.
                             #         Processes unique words in batches for efficiency.
                             #         """
                             #         unique_words = self.extract_unique_words(text)
                             #         unique_words_list = list(unique_words)
                             # 
                             #         stopwords_in_text = set()
                             #         total_words = len(unique_words_list)
                             # 
                             #         print(f"\nChecking {total_words} unique words against stopword embeddings...")
                             #         print(f"Batch size: {batch_size}")
                             # 
                             #         # Process in batches to reduce API calls
                             #         for i in range(0, total_words, batch_size):
                             #             batch = unique_words_list[i:i + batch_size]
                             # 
                             #             # Embed the batch
                             #             batch_embeddings = self.embedding_model.embed_texts(batch)
                             # 
                             #             # Cache embeddings
                             #             for word, embedding in zip(batch, batch_embeddings):
                             #                 self.word_embedding_cache[word] = embedding
                             # 
                                         # Check each word against stopword embeddings
                                         #             for word, word_embedding in zip(batch, batch_embeddings):
                                         #                 # Skip preserved words
                                         #                 if word in self.preserve_words:
                                         #                     continue
                                         # 
                                         #                 similarities = self.cosine_similarity_batch(word_embedding, self.stopword_embeddings)
                                         #                 max_similarity = np.max(similarities)
                                         # 
                                         #                 if max_similarity >= self.similarity_threshold:
                                         #                     stopwords_in_text.add(word)
                                         # 
                                         #             if (i // batch_size) % 10 == 0:
                                         #                 print(f"  Processed {i:,} / {total_words:,} words... "
                                         #                       f"Found {len(stopwords_in_text)} stopwords so far")
                                         # 
                                         #         print(f"\nTotal stopwords identified: {len(stopwords_in_text)}")
                                         #         return stopwords_in_text
                                         # 
                                         #     def remove_punctuation(self, text: str) -> str:
                                         #         """Remove punctuation except in file paths and URLs."""
                                         #         # Split into tokens
                                         #         tokens = text.split()
                                         #         cleaned_tokens = []
                                         # 
                                         #         for token in tokens:
                                         #             if self.is_file_path(token) or self.is_url(token):
                                         #                 # Preserve as-is
                                         #                 cleaned_tokens.append(token)
                                         #             else:
                                         #                 # Remove punctuation
                                         #                 cleaned = re.sub(r'[^\w\s\-\']', ' ', token)
                                         #                 cleaned = re.sub(r'\s+', ' ', cleaned).strip()
                                         #                 if cleaned:
                                         #                     cleaned_tokens.append(cleaned)
                                         # 
                                         #         return ' '.join(cleaned_tokens)
                                         # 
                                         #     def clean_text(self, text: str, chunk_size: int = 100000) -> str:
                                         #         """
                                         #         Clean large text by removing stopwords using embedding-based detection.
                                         # 
                                         #         Args:
                                         #             text: Input text (can be 10M+ words)
                                         #             chunk_size: Size of chunks for processing
                                         # 
                                         #         Returns:
                                         #             Cleaned text with stopwords removed
                                         #         """
                                         #         print("=" * 70)
                                         #         print("STARTING EMBEDDING-BASED STOPWORD REMOVAL")
                                         #         print("=" * 70)
                                         # 
                                         #         # Step 1: Build stopword set from text
                                         #         stopwords_in_text = self.build_stopword_set_from_text(text, batch_size=100)
                                         # 
                                         #         # Step 2: Remove punctuation
                                         #         print("\nRemoving punctuation...")
                                         #         text = self.remove_punctuation(text)
                                         # 
                                         #         # Step 3: Remove identified stopwords
                                         #         print(f"\nRemoving {len(stopwords_in_text)} stopwords from text...")
                                         #         tokens = text.split()
                                         # 
                                         #         filtered_tokens = []
                                         #         removed_count = 0
                                         # 
                                         #         for i, token in enumerate(tokens):
                                         #             token_lower = token.lower()
                                         # 
                                         #             # Keep if not in stopword set or if it's a preserved word
                                         #             if token_lower not in stopwords_in_text or token_lower in self.preserve_words:
                                         #                 filtered_tokens.append(token_lower)
                                         #             else:
                                         #                 removed_count += 1
                                         # 
                                         #             if i % 100000 == 0 and i > 0:
                                         #                 print(f"  Processed {i:,} / {len(tokens):,} tokens...")
                                         # 
                                         #         print(f"\nRemoved {removed_count:,} stopword instances")
                                         #         print(f"Remaining tokens: {len(filtered_tokens):,}")
                                         # 
                                         #         # Join and clean extra whitespace
                                         #         cleaned = ' '.join(filtered_tokens)
                                         #         cleaned = re.sub(r'\s+', ' ', cleaned).strip()
                                         # 
                                         #         print("\n" + "=" * 70)
                                         #         print("CLEANING COMPLETE")
                                         #         print("=" * 70)
                                         # 
                                         #         return cleaned
                                         # 
                                         # 
                                         # # Example usage
                                         # if __name__ == "__main__":
                                         #     # Initialize embedding model
                                         #     print("Initializing Azure Embedding Model...")
                                         #     embedding_model = AzureEmbeddingModel()
                                         # 
                                         #     # Initialize cleaner with similarity threshold
                                         #     # Higher threshold = stricter matching (only very similar words removed)
                                         #     # Lower threshold = looser matching (more words removed)
                                         #     cleaner = EmbeddingBasedStopwordCleaner(
                                         #         similarity_threshold=0.75
                                         #     )
                                         # 
                                         #     # Example with smaller text
                                         #     sample_text = """
                                         #     This is not a simple test. The file located at /home/user/documents/data.txt 
                                         #     contains very important information that we should not ignore. There are many 
                                         #     things in the world, but nothing is quite like this example. You can find more 
                                         #     at https://www.example.com for additional details. However, we must never 
                                         #     forget the importance of proper data handling.
                                         #     """
                                         # 
                                         #     print("\n" + "=" * 70)
                                         #     print("EXAMPLE WITH SMALL TEXT")
                                         #     print("=" * 70)
                                         #     print(f"\nOriginal text:\n{sample_text}")
                                         # 
                                         #     cleaned = cleaner.clean_text(sample_text)
                                         # 
                                         #     print(f"\nCleaned text:\n{cleaned}")
                                         # 
                                         #     # For 10M word text, you would use:
                                         #     # with open('large_file.txt', 'r') as f:
                                         #     #     large_text = f.read()
                                         #     # cleaned_large = cleaner.clean_text(large_text, chunk_size=100000)")")")")")")")")")")")")"]]")")}]"""