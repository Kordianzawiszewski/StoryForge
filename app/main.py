from fastapi import FastAPI

from app.schemas.episode import EpisodeRequest
from app.services.image_service import generate_episode_images
from app.schemas.project import EpisodeProject
from app.services.charcter_service import generate_character_bible
from app.services.episode_service import generate_episode, generate_outline
from app.services.image_prompt_service import generate_image_plan
from app.services.reference_image_service import generate_character_reference_images
from app.services.scene_service import generate_scenes
from app.services.video_service import generate_episode_videos
from app.services.world_service import generate_world_bible
from utils.output_paths import create_episode_output_dir

app = FastAPI(
    title="StoryForge AI",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "StoryForge AI is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/episodes/generate", response_model=EpisodeProject)
async def create_episode(episode: EpisodeRequest) -> EpisodeProject:
    episode_output_dir = create_episode_output_dir()

    outline = await generate_outline(episode)

    generated_episode = await generate_episode(episode, outline)

    scene_plan = await generate_scenes(episode, generated_episode)

    character_bible = await generate_character_bible(episode, generated_episode, scene_plan)

    world_bible = await generate_world_bible(episode, generated_episode, scene_plan)

    character_reference_images = await generate_character_reference_images(character_bible, episode_output_dir)

    image_plan = await generate_image_plan(generated_episode, scene_plan, character_bible, world_bible)

    images = await generate_episode_images(image_plan, character_reference_images, episode_output_dir)

    videos = await generate_episode_videos(scene_plan, images, episode_output_dir)

    return EpisodeProject(
        episode=generated_episode,
        scene_plan=scene_plan,
        character_bible=character_bible,
        world_bible=world_bible,
        character_reference_images=character_reference_images,
        image_plan=image_plan,
        images=images,
        videos=videos
    )