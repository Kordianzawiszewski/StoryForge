import asyncio
from pathlib import Path

from app.config import VIDEO_PROVIDER, SCENE_CLIP_DURATION_SECONDS
from app.providers.gemini.video import generate_video_gemini
from app.schemas.scene import EpisodeScenePlan
from app.schemas.image import EpisodeImages
from app.schemas.video import EpisodeVideos


VIDEO_PROVIDERS = {
    "gemini": generate_video_gemini,
}

provider = VIDEO_PROVIDERS.get(VIDEO_PROVIDER)

if provider is None:
    raise RuntimeError(f"Unknown video provider: {VIDEO_PROVIDER}")


async def generate_episode_videos(scene_plan: EpisodeScenePlan, images: EpisodeImages, episode_output_dir: Path) -> EpisodeVideos:
    generated_videos = []

    for scene in scene_plan.scenes:
        scene_image = None

        for image in images.images:
            if image.scene_number == scene.number:
                scene_image = image
                break

        if scene_image is None:
            raise RuntimeError(
                f"No image found for scene {scene.number}"
            )

        video_prompt = f"""
       Generate a {SCENE_CLIP_DURATION_SECONDS}-second cinematic clip based on this scene.

        Scene number:
        {scene.number}

        Location:
        {scene.location}

        Time of day:
        {scene.time_of_day}

        Characters:
        {", ".join(scene.characters)}

        Scene action:
        {scene.visual_description}

        Dialogue or narration:
        {scene.dialogue_or_narration}

        Audio context:
        {scene.audio_cues}

        Intended duration:
        {scene.estimated_duration_seconds} seconds

        Requirements:
        - Follow the described scene action closely.
        - Preserve the appearance of the characters and environment from the provided image.
        - Use natural character movement.
        - Use cinematic camera movement when appropriate.
        - Do not introduce new characters or objects unless required by the scene.
        - Do not change the location or character identity.
        """

        video = await asyncio.to_thread(
            provider,
            scene.number,
            scene_image.file_path,
            video_prompt,
            episode_output_dir
        )

        generated_videos.append(video)

        break

    return EpisodeVideos(videos=generated_videos)