import os
from openai import AzureOpenAI
from dotenv import load_dotenv
from typing import List, Dict, Optional
from pathlib import Path
import json

class AzureLLMModel:
    """Wrapper for Azure OpenAI chat completion model."""

    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("AZURE_LLM_API_KEY")  # Separate key for LLM if needed
        self.azure_endpoint = os.getenv("AZURE_LLM_ENDPOINT")
        self.api_version = os.getenv("AZURE_LLM_API_VERSION", "2024-02-15-preview")
        self.deployment = os.getenv("AZURE_LLM_DEPLOYMENT_NAME", "gpt-4.1")

        # load default temperature from runtime_config if available
        try:
            repo_root = Path(__file__).resolve().parent.parent.parent
            cfg_path = repo_root / "src" / "chatbot_and_artifact" / "config" / "runtime_config.json"
            if cfg_path.exists():
                with open(cfg_path, 'r', encoding='utf-8') as _f:
                    rc = json.load(_f)
                    self.default_temperature = float(rc.get('llm_client', {}).get('default_temperature', 0.1))
            else:
                self.default_temperature = float(os.getenv('AZURE_LLM_DEFAULT_TEMPERATURE', 0.1))
        except Exception:
            self.default_temperature = float(os.getenv('AZURE_LLM_DEFAULT_TEMPERATURE', 0.1))

        # Initialize Azure OpenAI client
        self.client = AzureOpenAI(
            azure_endpoint=self.azure_endpoint,
            api_key=self.api_key,
            api_version=self.api_version
        )

    def create_completion(
            self,
            messages: List[Dict[str, str]],
            max_tokens: int = 1000,
            temperature: float = 0.1,
            top_p: float = 0.0,
            **kwargs
    ) -> str:
        """
        Create a chat completion using Azure OpenAI.

        Args:
            messages: List of message dicts with 'role' and 'content'
            max_tokens: Maximum tokens in response
            temperature: Sampling temperature
            top_p: Nucleus sampling parameter
            **kwargs: Additional parameters for the API

        Returns:
            The content of the completion
        """
        response = self.client.chat.completions.create(
            model=self.deployment,
            messages=messages,
            max_tokens=max_tokens,
            temperature=self.default_temperature,
            #top_p=0,
            **kwargs
        )
        return response.choices[0].message.content.strip()

    def create_completion_raw(
            self,
            messages: List[Dict[str, str]],
            max_tokens: int = 1000,
            temperature: float = 0.7,
            **kwargs
    ):
        """
        Create a chat completion and return the raw response object.

        Args:
            messages: List of message dicts with 'role' and 'content'
            max_tokens: Maximum tokens in response
            temperature: Sampling temperature
            **kwargs: Additional parameters for the API

        Returns:
            The raw response object from Azure OpenAI
        """
        return self.client.chat.completions.create(
            model=self.deployment,
            messages=messages,
            max_tokens=max_tokens,
            temperature=self.default_temperature,
            **kwargs
        )


if __name__ == "__main__":
    # Test the Azure LLM model
    azure_llm = AzureLLMModel()

    test_messages = [
        {"role": "user", "content": "What is the capital of France?"}
    ]

    response = azure_llm.create_completion(test_messages, max_tokens=100)
    print("Response:", response)