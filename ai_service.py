"""
Enterprise Local Gemma 4 Client Interface
"""

import os
from typing import Dict, Any, Optional
import ollama


class GemmaAIService:
    def __init__(self, model_name: str = "gemma4-enterprise", host: str = "http://localhost:11434"):
        self.model_name = model_name
        self.client = ollama.Client(host=host)

    def generate_response(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Sends a text prompt to the local Gemma 4 instance and returns the response."""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        try:
            response = self.client.chat(model=self.model_name, messages=messages)
            return response['message']['content']
        except Exception as e:
            return f"Error communicating with local Gemma 4 model: {str(e)}"

    def stream_response(self, prompt: str):
        """Streams response tokens in real-time."""
        try:
            stream = self.client.chat(
                model=self.model_name,
                messages=[{"role": "user", "content": prompt}],
                stream=True
            )
            for chunk in stream:
                yield chunk['message']['content']
        except Exception as e:
            yield f"Error: {str(e)}"


if __name__ == "__main__":
    # Self-test execution
    ai = GemmaAIService()
    print("Testing local Gemma 4 integration...")
    result = ai.generate_response("Summarize the goal of an enterprise AI integration project.")
    print("\n--- Model Output ---")
    print(result)