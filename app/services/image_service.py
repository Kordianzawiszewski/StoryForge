from pathlib import Path

from app.config import IMAGE_PROVIDER
from app.providers.gemini.image import generate_image_gemini
from app.schemas.image import EpisodeImagePlan, EpisodeImages
from app.providers.image_mock import generate_image_mock
from app.schemas.reference_image import CharacterReferenceImages

IMAGE_PROVIDERS = {
    "mock": generate_image_mock,
    "gemini": generate_image_gemini,
}

provider = IMAGE_PROVIDERS.get(IMAGE_PROVIDER)

if provider is None:
    raise RuntimeError(f"Unknown image provider: {IMAGE_PROVIDER}")

async def generate_episode_images(image_plan: EpisodeImagePlan, character_reference_images: CharacterReferenceImages,  episode_output_dir: Path) -> EpisodeImages:
    generated_images = []

    for image_prompt in image_plan.image_prompts:
        scene_reference_paths = []

        for character_in_image_prompt in image_prompt.characters:
            for character_reference_image in character_reference_images.images:
                if character_in_image_prompt == character_reference_image.character_name:
                    scene_reference_paths.append(character_reference_image.file_path)

        image = await provider(image_prompt, scene_reference_paths, episode_output_dir)
        generated_images.append(image)

    return EpisodeImages(images=generated_images)