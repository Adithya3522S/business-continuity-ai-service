import os
import requests

from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL")


class GroqClient:

    @staticmethod
    def generate(prompt):

        url = "https://api.groq.com/openai/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are an expert business continuity planner."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.3,
            "max_tokens": 500
        }

        try:

            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=15
            )

            response.raise_for_status()

            data = response.json()

            return {
                "success": True,
                "content": data["choices"][0]["message"]["content"]
            }

        except Exception as e:

            print("Groq Error:", str(e))

            return {
                "success": False,
                "is_fallback": True,
                "content": "AI service temporarily unavailable."
            }