from google import genai

from config.settings import settings


class GeminiGenerator:

    def __init__(self):

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = settings.GEMINI_MODEL

    def generate(self, system_prompt: str, user_prompt: str):

        response = self.client.models.generate_content(
            model=self.model,
            config={
                "system_instruction": system_prompt,
                "temperature": 0.2,
            },
            contents=user_prompt,
        )

        return response.text