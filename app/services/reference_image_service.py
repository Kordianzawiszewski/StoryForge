from pathlib import Path

from app.config import IMAGE_PROVIDER
from app.providers.gemini.image import generate_character_reference_image
from app.schemas.character import CharacterBible
from app.schemas.reference_image import CharacterReferenceImages

IMAGE_PROVIDERS = {
    "gemini": generate_character_reference_image,
}

provider = IMAGE_PROVIDERS.get(IMAGE_PROVIDER)

if provider is None:
    raise RuntimeError(f"Unknown image provider: {IMAGE_PROVIDER}")

async def generate_character_reference_images(character_bible: CharacterBible, episode_output_dir: Path) -> CharacterReferenceImages:
    reference_images = []

    for character in character_bible.characters:
        image = await provider(character, episode_output_dir)
        reference_images.append(image)

    return CharacterReferenceImages(images=reference_images)