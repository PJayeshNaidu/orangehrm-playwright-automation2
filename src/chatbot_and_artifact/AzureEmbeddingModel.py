"""
Original AzureOpenAI-based implementation is preserved below as a reference.
It has been commented out and replaced with a spaCy `en_core_web_lg` based
implementation for local testing where Azure deployments are not available.

To restore Azure usage, replace the spaCy implementation or remove the
original implementation block below and re-enable AzureOpenAI code.
"""

import os
from openai import AzureOpenAI
from dotenv import load_dotenv
import numpy as np
from typing import List

class AzureEmbeddingModel:
    """Wrapper for Azure OpenAI embedding model."""
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("API_KEY")
        self.azure_endpoint = os.getenv("AZURE_ENDPOINT")
        self.api_version = os.getenv("API_VERSION")
        self.deployment = os.getenv("DEPLOYMENT_NAME")

        # Important: specify api_version and endpoint for Azure
        self.client = AzureOpenAI(
            azure_endpoint=self.azure_endpoint,
            api_key=self.api_key,
            api_version=self.api_version
        )

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        """Embed a list of texts via Azure OpenAI embeddings."""
        # Azure expects 'input' not 'inputs'
        response = self.client.embeddings.create(
            model=self.deployment,  # Azure uses deployment name here
            input=texts
        )
        embeddings = [np.array(data.embedding, dtype=np.float32) for data in response.data]
        return np.vstack(embeddings)

    def embed_text(self, text: str) -> np.ndarray:
        """Embed a single text."""
        response = self.client.embeddings.create(
            model=self.deployment,
            input=[text]
        )
        return np.array(response.data[0].embedding, dtype=np.float32)

    def get_dim(self) -> int:
        emb = self.embed_text("dimension check")
        return emb.shape[0]

if __name__=="__main__":
    temp = AzureEmbeddingModel()
    print(temp.embed_texts(["hello","world"]))
    print(temp.embed_text("hello"))



# # === spaCy-based local embedding implementation ===
# import os
# from dotenv import load_dotenv
# import numpy as np
# from typing import List

# load_dotenv()

# try:
#     import spacy
# except Exception as e:
#     raise ImportError(
#         "spaCy is required for the local embedding implementation. "
#         "Install it with: pip install spacy"
#     ) from e


# class AzureEmbeddingModel:
#     """Local embedding fallback using spaCy's `en_core_web_lg` model.

#     This class intentionally keeps the original name (`AzureEmbeddingModel`)
#     so the rest of the codebase (which imports that symbol) continues to work
#     without changes. It provides the same interface used by the extractor:
#       - embed_texts(texts: List[str]) -> np.ndarray
#       - embed_text(text: str) -> np.ndarray
#       - get_dim() -> int
#     """

#     def __init__(self):
#         self.model_name = os.getenv("SPACY_MODEL", "en_core_web_lg")
#         try:
#             # Try to load the specified model
#             self.nlp = spacy.load(self.model_name)
#         except Exception as e:
#             # Provide actionable error message
#             raise RuntimeError(
#                 f"Could not load spaCy model '{self.model_name}'.\n"
#                 "Install it with: python -m spacy download en_core_web_lg"
#             ) from e

#     def embed_texts(self, texts: List[str]) -> np.ndarray:
#         """Embed a list of texts using spaCy vectors.

#         Returns a 2D numpy array of shape (len(texts), dim) with dtype float32.
#         """
#         vectors = []
#         for doc in self.nlp.pipe(texts, batch_size=50):
#             vec = doc.vector
#             vectors.append(np.asarray(vec, dtype=np.float32))
#         return np.vstack(vectors)

#     def embed_text(self, text: str) -> np.ndarray:
#         """Embed a single text and return a 1D numpy array."""
#         doc = self.nlp(text)
#         return np.asarray(doc.vector, dtype=np.float32)

#     def get_dim(self) -> int:
#         """Return embedding dimensionality (e.g., 300 for en_core_web_lg)."""
#         # Use a short test string to determine vector size
#         vec = self.embed_text("dimension check")
#         return int(vec.shape[0])


# if __name__ == "__main__":
#     emb = AzureEmbeddingModel()
#     print("Loaded spaCy model:", getattr(emb, 'model_name', 'unknown'))
#     print("Embedding dimension:", emb.get_dim())
#     samples = ["hello world", "user account creation", "payment processing"]
#     embs = emb.embed_texts(samples)
#     print("Embeddings shape:", embs.shape)
#     print("First vector (truncated):", embs[0][:8])