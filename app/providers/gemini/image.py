import asyncio
import os
from pathlib import Path
from PIL import Image

from google import genai
from google.genai import types, errors
from dotenv import load_dotenv

from app.config import GEMINI_MODEL_IMAGES
from app.schemas.character import Character
from app.schemas.image import SceneImagePrompt, GeneratedImage
from app.schemas.reference_image import CharacterReferenceImage

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
RETRIES = 3

if API_KEY is None:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=API_KEY)


async def generate_image_gemini(image_prompt: SceneImagePrompt, reference_image_paths: list[str], episode_output_dir: Path) -> GeneratedImage:
    delay = 2

    output_dir = episode_output_dir / "images" / "scenes"
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / f"scene_{image_prompt.scene_number}.png"

    full_prompt = f"""
    {image_prompt.prompt}

    Style notes:
    {image_prompt.style_notes or ""}

    Avoid:
    {image_prompt.negative_prompt or ""}

    Important:
    Use the provided reference images to preserve character identity and visual consistency.
    Keep the same face, hairstyle, clothing, and distinctive features.
    Do not redesign recurring characters.
    """

    contents = [full_prompt]

    for reference_image_path in reference_image_paths:
        with Image.open(reference_image_path) as reference_image:
            contents.append(reference_image.copy())

    for attempt in range(RETRIES):
        try:
            response = await client.aio.models.generate_content(
                model=GEMINI_MODEL_IMAGES,
                contents=contents,
                config=types.GenerateContentConfig(
                    response_modalities=["Image"]
                )
            )

            for part in response.parts:
                if part.inline_data is not None:
                    image = part.as_image()
                    image.save(file_path)

                    return GeneratedImage(
                        scene_number=image_prompt.scene_number,
                        file_path=str(file_path),
                        provider="gemini",
                        prompt=image_prompt.prompt
                    )

        except errors.ServerError as error:
            if error.code != 503:
                raise

            if attempt == RETRIES - 1:
                raise

            await asyncio.sleep(delay)
            delay *= 2

    raise RuntimeError(
        f"Gemini did not return an image for scene {image_prompt.scene_number}"
    )

async def generate_character_reference_image(character: Character, episode_output_dir: Path) -> CharacterReferenceImage:
    delay = 2

    output_dir = episode_output_dir / "images" / "characters"
    output_dir.mkdir(parents=True, exist_ok=True)

    safe_name = character.name.lower().replace(" ", "_")
    file_path = output_dir / f"{safe_name}.png"

    prompt = f"""
    Create a clean character reference image for consistent reuse across multiple scenes.

    Character:
    {character.visual_prompt}

    Requirements:
    - Show only this character.
    - Keep the character's identity clear and visually distinctive.
    - Neutral or simple background.
    - Neutral pose.
    - Full upper body or three-quarter view.
    - Clearly visible face, hairstyle, clothing, and distinctive features.
    - Avoid dramatic scene-specific lighting.
    - Avoid temporary emotions or actions.
    - Do not include text, labels, captions, or watermarks.
    - The image will be used as a visual reference for generating the same character in later scenes.
    """

    for attempt in range(RETRIES):
        try:
            response = await client.aio.models.generate_content(
                model=GEMINI_MODEL_IMAGES,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["Image"]
                )
            )

            for part in response.parts:
                if part.inline_data is not None:
                    image = part.as_image()
                    image.save(file_path)

                    return CharacterReferenceImage(
                        character_name=character.name,
                        file_path=str(file_path),
                        provider="gemini",
                        prompt=prompt
                    )

        except errors.ServerError as error:
            if error.code != 503:
                raise

            if attempt == RETRIES - 1:
                raise

            await asyncio.sleep(delay)
            delay *= 2

    raise RuntimeError(
        f"Gemini did not return a reference image for character {character.name}"
    )