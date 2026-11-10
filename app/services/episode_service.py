import os
import asyncio

from app.schemas.episode import EpisodeRequest, EpisodeResponse
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
RETRIES = 3

if API_KEY is None:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(
    api_key=API_KEY,
    #http_options=types.HttpOptions(
     #   timeout=60000
    #)
)

async def generate_episode(data: EpisodeRequest) -> EpisodeResponse:
    prompt = f"""
    You are a professional screenwriter creating short animated story episodes for teenagers and young adults.

    Create an original story based on the following input:

    Topic: {data.topic}
    Genre: {data.genre}
    Target duration: approximately {data.duration_minutes} minutes

    Requirements:
    - The story must have a clear beginning, development, climax, and ending.
    - Avoid generic plots, clichés, predictable twists, and childish dialogue.
    - Characters should have understandable motivations.
    - Events should follow logically from previous events.
    - Dialogue should sound natural and serve the story.
    - Do not resolve major conflicts too easily.
    - Keep the pacing appropriate for the requested duration.
    - The story should be suitable for an animated YouTube video aimed at teenagers and young adults.
    - Do not include explanations outside the requested output.

    Generate:

    1. title
    A short, memorable title.

    2. logline
    One or two sentences summarizing the central conflict.

    3. outline
    A chronological list of the major story beats. Each point should describe a meaningful development in the plot.

    4. script
    The complete screenplay for the episode.

    The screenplay should:
    - be divided into scenes,
    - describe important actions and locations,
    - contain dialogue where appropriate,
    - avoid excessive narrator exposition,
    - show events through character actions whenever possible,
    - be long enough to roughly match the requested duration.

    Return only the requested structured content.
    """

    delay = 2

    for attempt in range(RETRIES):
        try:
            response = await client.aio.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_json_schema": EpisodeResponse.model_json_schema()
                }
            )

            return EpisodeResponse.model_validate_json(response.text)

        except errors.ServerError as error:
            if error.code != 503:
                raise

            if attempt == RETRIES - 1:
                raise

            await asyncio.sleep(delay)
            delay *= 2
