from app.schemas.image import EpisodeImagePlan, EpisodeImages
from app.providers.image_mock import generate_image_mock

async def generate_episode_images(image_plan: EpisodeImagePlan) -> EpisodeImages:
    generated_images = []

    for image_prompt in image_plan.image_prompts:
        image = await generate_image_mock(image_prompt)
        generated_images.append(image)

    return EpisodeImages(images=generated_images)