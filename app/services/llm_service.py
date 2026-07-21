import time

from groq import Groq

from app.config.settings import settings


class LLMService:

    def __init__(self):
        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def generate_response(self, prompt: str) -> str:

        retries = 5

        for attempt in range(retries):

            try:

                response = self.client.chat.completions.create(
                    model=settings.MODEL_NAME,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt,
                        }
                    ],
                    max_tokens=800,
                    temperature=0.2,
                )

                print("=" * 80)
                print("Groq Response:")
                print(response)
                print("=" * 80)

                if (
                    response.choices
                    and response.choices[0].message.content
                ):
                    return response.choices[0].message.content.strip()

                raise Exception(
                    "No response content returned by Groq."
                )

            except Exception as e:

                error = str(e)

                print("=" * 80)
                print("Groq Error:")
                print(error)
                print("=" * 80)

                # Retry on rate limit
                if "429" in error or "rate limit" in error.lower():

                    retry_after = min(
                        2 ** attempt,
                        30,
                    )

                    print(
                        f"Rate limited. Retrying in {retry_after} seconds..."
                    )

                    time.sleep(retry_after)

                    continue

                raise Exception(
                    f"Groq Error:\n{error}"
                )

        raise Exception(
            "Groq rate limit exceeded after multiple retries."
        )