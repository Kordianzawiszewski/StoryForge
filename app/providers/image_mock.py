from pathlib import Path

from app.schemas.image import SceneImagePrompt, GeneratedImage
from app.schemas.reference_image import CharacterReferenceImage


async def generate_image_mock(image_prompt: SceneImagePrompt, reference_image_paths: list[str], episode_output_dir: Path) -> GeneratedImage:
    return GeneratedImage(
        scene_number=image_prompt.scene_number,
        file_path=f"generated_images/scene_{image_prompt.scene_number}.png",
        provider="mock",
        prompt=image_prompt.prompt,
    )