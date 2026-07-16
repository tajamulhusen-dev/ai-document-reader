import os
from src.config import Config
from google import genai
from src.exceptions import LLMServiceError


class LLMService:
    def __init__(self):
        self.client = genai.Client(api_key=Config.API_KEY)
        self.model = Config.MODEL

    def ask(self, document_text: str, question: str) -> str:
        prompt = f"""
You are an AI document assistant.
Answer ONLY using the information in the document.
If the answer cannot be found in the document, reply:
"I couldn't find that information in the document."
Document:
{document_text}
Question:
{question}
"""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )
            return response.text.strip().replace("*", "")
        except Exception as e:
            raise LLMServiceError(str(e))
