from app.schemas.image import SceneImagePrompt, GeneratedImage


async def generate_image_mock(image_prompt: SceneImagePrompt) -> GeneratedImage:
    return GeneratedImage(
        scene_number=image_prompt.scene_number,
        file_path=f"generated_images/scene_{image_prompt.scene_number}.png",
        provider="mock",
        prompt=image_prompt.prompt,
    )