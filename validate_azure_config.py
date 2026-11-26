"""
Validation script to verify Azure OpenAI configuration is properly set up
for both LLM and Embeddings with separate keys.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def validate_env_vars():
    """Validate that all required environment variables are set."""
    
    # LLM environment variables
    llm_vars = {
        "AZURE_LLM_API_KEY": os.environ.get("AZURE_LLM_API_KEY"),
        "AZURE_LLM_ENDPOINT": os.environ.get("AZURE_LLM_ENDPOINT"),
        "AZURE_LLM_API_VERSION": os.environ.get("AZURE_LLM_API_VERSION"),
        "AZURE_LLM_DEPLOYMENT": os.environ.get("AZURE_LLM_DEPLOYMENT"),
    }
    
    # Embeddings environment variables
    embeddings_vars = {
        "AZURE_EMBEDDINGS_API_KEY": os.environ.get("AZURE_EMBEDDINGS_API_KEY"),
        "AZURE_EMBEDDINGS_ENDPOINT": os.environ.get("AZURE_EMBEDDINGS_ENDPOINT"),
        "AZURE_EMBEDDINGS_API_VERSION": os.environ.get("AZURE_EMBEDDINGS_API_VERSION"),
        "AZURE_EMBEDDINGS_DEPLOYMENT": os.environ.get("AZURE_EMBEDDINGS_DEPLOYMENT"),
    }
    
    print("=" * 60)
    print("Azure OpenAI Configuration Validation")
    print("=" * 60)
    
    # Check LLM configuration
    print("\n📦 LLM Configuration:")
    print("-" * 40)
    llm_valid = True
    for var, value in llm_vars.items():
        if value and value != "<your_azure_llm_key>":
            masked_value = value[:8] + "..." if len(value) > 8 else "***"
            print(f"  ✅ {var}: {masked_value}")
        else:
            print(f"  ❌ {var}: NOT SET or placeholder")
            llm_valid = False
    
    # Check Embeddings configuration
    print("\n🔗 Embeddings Configuration:")
    print("-" * 40)
    embeddings_valid = True
    for var, value in embeddings_vars.items():
        if value and value != "<your_azure_embeddings_key>":
            masked_value = value[:8] + "..." if len(value) > 8 else "***"
            print(f"  ✅ {var}: {masked_value}")
        else:
            print(f"  ❌ {var}: NOT SET or placeholder")
            embeddings_valid = False
    
    print("\n" + "=" * 60)
    
    # Summary
    if llm_valid and embeddings_valid:
        print("✅ All Azure configurations are properly set!")
        return True
    else:
        if not llm_valid:
            print("⚠️  LLM configuration is incomplete!")
        if not embeddings_valid:
            print("⚠️  Embeddings configuration is incomplete!")
        print("\nPlease update your .env file with the correct values.")
        return False


def test_llm_connection():
    """Test the LLM connection (optional - requires valid API key)."""
    try:
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        from llm_client import LLMClient
        
        print("\n🔌 Testing LLM Connection...")
        print("-" * 40)
        
        client = LLMClient(provider_override="azure")
        print(f"  Provider: {client.provider}")
        print(f"  Model: {client.model}")
        print(f"  Endpoint: {client.endpoint}")
        print(f"  ✅ LLM Client initialized successfully!")
        return True
    except Exception as e:
        print(f"  ❌ LLM Client initialization failed: {e}")
        return False


def test_embeddings_connection():
    """Test the embeddings connection (optional - requires valid API key)."""
    try:
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        from embedding_client import EmbeddingsClient
        
        print("\n🔌 Testing Embeddings Connection...")
        print("-" * 40)
        
        client = EmbeddingsClient(provider_override="azure")
        print(f"  Provider: {client.provider}")
        print(f"  Model: {client.model}")
        print(f"  Endpoint: {client.endpoint}")
        print(f"  ✅ Embeddings Client initialized successfully!")
        return True
    except Exception as e:
        print(f"  ❌ Embeddings Client initialization failed: {e}")
        return False


def main(argv=None):
    print()
    env_valid = validate_env_vars()

    if env_valid:
        print("\n" + "=" * 60)
        print("Testing Client Initialization (no API calls)")
        print("=" * 60)
        test_llm_connection()
        test_embeddings_connection()

    print("\n" + "=" * 60)
    print("Validation Complete!")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()
