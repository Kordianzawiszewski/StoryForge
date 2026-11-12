import os
import asyncio
from google import genai
from google.genai import errors
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
RETRIES = 3

if API_KEY is None:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(
    api_key=API_KEY,
)

async def generate_structured_content(prompt, response_schema, model):
    delay = 2

    for attempt in range(RETRIES):
        try:
            response = await client.aio.models.generate_content(
                model=model,
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_json_schema": response_schema.model_json_schema()
                }
            )

            return response_schema.model_validate_json(response.text)

        except errors.ServerError as error:
            if error.code != 503:
                raise

            if attempt == RETRIES - 1:
                raise

            await asyncio.sleep(delay)
            delay *= 2