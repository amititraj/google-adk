from google.adk.models.lite_llm import LiteLlm
import os

def get_github_model() -> LiteLlm:
    """Returns a LiteLlm instance configured for GitHub's GPT-4o model."""
    return LiteLlm(
        model="github//gpt-4.1", 
        api_key=os.getenv("GITHUB_API_KEY"),
        api_base="https://models.github.ai/inference/"
    )
