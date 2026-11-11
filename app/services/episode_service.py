import os
import asyncio

from app.schemas.episode import EpisodeRequest, EpisodeResponse, EpisodeOutline, EpisodeScript
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
RETRIES = 3

if API_KEY is None:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(
    api_key=API_KEY,
)

async def generate_outline(data:EpisodeRequest) -> EpisodeOutline:
    prompt = f"""
        You are a professional story planner for short animated episodes aimed at teenagers and young adults.

        Create a strong story concept and outline based on the following input:
        
        Topic: {data.topic}
        Genre: {data.genre}
        Target duration: approximately {data.duration_minutes} minutes
        Output language: {data.language}
        
        Requirements:
        - Write the entire response in {data.language}.
        - Create an original story.
        - The story must have a clear beginning, escalation, climax, and ending.
        - Avoid generic plots, obvious clichés, predictable twists, and childish ideas.
        - The main character should have a clear goal or motivation.
        - The central conflict should create meaningful consequences.
        - Events must follow logically from one another.
        - The ending should result from the character's decisions, not from a random coincidence.
        - Do not resolve the main conflict too easily.
        - Keep the scope appropriate for an approximately {data.duration_minutes}-minute animated episode.
        - The outline should be detailed enough to later generate a complete screenplay from it.
        - Do not write the screenplay yet.
        - Do not include dialogue.
        - Do not include explanations, comments, or notes outside the structured output.
        
        Generate:
        1. title
           A short and memorable title.
        
        2. logline
           One or two sentences describing the protagonist, central conflict, and stakes.
        
        3. outline
           A chronological list of the major story beats.
           Each point should describe a meaningful development in the plot.
           Include enough detail to clearly understand how one event leads to the next.
    """

    delay = 2

    for attempt in range(RETRIES):
        try:
            response = await client.aio.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_json_schema": EpisodeOutline.model_json_schema()
                }
            )

            return EpisodeOutline.model_validate_json(response.text)

        except errors.ServerError as error:
            if error.code != 503:
                raise

            if attempt == RETRIES - 1:
                raise

            await asyncio.sleep(delay)
            delay *= 2

async def generate_episode(data: EpisodeRequest, outline: EpisodeOutline) -> EpisodeResponse:
    prompt = f"""
        You are a professional screenwriter creating short animated story episodes for teenagers and young adults.

        Your task is to write the complete screenplay based strictly on the approved story outline below.
        
        Original topic: {data.topic}
        Genre: {data.genre}
        Target duration: approximately {data.duration_minutes} minutes
        Output language: {data.language}
        
        Approved title:
        {outline.title}
        
        Approved logline:
        {outline.logline}
        
        Approved story outline:
        {outline.outline}
        
        Requirements:
        - Write the entire screenplay in {data.language}.
        - Follow the approved outline closely.
        - Do not change the core premise, central conflict, climax, or ending.
        - Do not introduce major new plotlines that are not supported by the outline.
        - Expand each story beat into concrete scenes, actions, and dialogue.
        - Characters must have clear motivations and consistent behavior.
        - Events must follow logically from one another.
        - Dialogue should sound natural and serve the story.
        - Avoid childish dialogue, generic filler, exposition dumps, and unnecessary narration.
        - Show important information through actions, dialogue, and visual details whenever possible.
        - Avoid meaningless technical jargon. If fictional technology or supernatural rules are used, make them simple and understandable to the viewer.
        - Do not let characters reach correct conclusions unrealistically quickly. Important discoveries should be earned through clues, observations, or previous events.
        - Establish important rules, objects, technologies, or abilities before they become necessary to solve the main conflict.
        - Build tension progressively.
        - Do not resolve the main conflict too easily.
        - Give the climax and ending enough space to feel earned.
        - Maintain continuity between scenes.
        - Keep the pacing appropriate for the requested duration.
        - The screenplay should be suitable for an animated YouTube episode aimed at teenagers and young adults.
        
        The screenplay should:
        - be divided into clearly separated scenes,
        - identify locations and time of day when useful,
        - describe visually important actions,
        - include dialogue where appropriate,
        - avoid excessive narrator exposition,
        - be written so that it can later be divided into visual shots or animation scenes,
        - be long enough to approximately match the requested duration.
        
        Return only the screenplay in the structured output.
        Do not return the title, logline, outline, analysis, comments, or explanations.
            """

    delay = 2

    for attempt in range(RETRIES):
        try:
            response = await client.aio.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_json_schema": EpisodeScript.model_json_schema()
                }
            )

            episode_script = EpisodeScript.model_validate_json(response.text)

            return EpisodeResponse(
                title=outline.title,
                logline=outline.logline,
                outline=outline.outline,
                script=episode_script.script,
            )

        except errors.ServerError as error:
            if error.code != 503:
                raise

            if attempt == RETRIES - 1:
                raise

            await asyncio.sleep(delay)
            delay *= 2
