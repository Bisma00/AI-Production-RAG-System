import time

from openai import OpenAI

from app.config.settings import settings

from app.utils.logger import logger


client = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key=settings.OPENROUTER_API_KEY
)


class LLMClient:

    def __init__(self):

       self.models = [

            "openai/gpt-3.5-turbo",

            "anthropic/claude-3-haiku"
        ]

    def generate(self, prompt):

        for model in self.models:

            retries = 3

            for attempt in range(retries):

                try:

                    logger.info(
                        f"Trying model: {model}"
                    )

                    response = client.chat.completions.create(

                        model=model,

                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],

                        temperature=0.3,

                        max_tokens=300
                    )

                    return {

                        "answer": response.choices[0].message.content,

                        "model": model
                    }

                except Exception as e:

                    logger.warning(
                        f"Attempt {attempt+1} failed for {model}: {str(e)}"
                    )

                    time.sleep(2)

                    continue

        return {

            "answer": "LLM generation failed after all fallback attempts.",

            "model": None
        }