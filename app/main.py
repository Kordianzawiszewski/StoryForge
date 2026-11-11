from fastapi import FastAPI

from app.schemas.episode import EpisodeRequest, EpisodeResponse
from app.services.episode_service import generate_episode, generate_outline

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

@app.post("/episodes/generate", response_model=EpisodeResponse)
async def create_episode(episode: EpisodeRequest):
    outline = await generate_outline(episode)

    return await generate_episode(episode, outline)