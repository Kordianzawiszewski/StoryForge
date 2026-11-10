from fastapi import FastAPI

from app.schemas.episode import EpisodeRequest, EpisodeResponse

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
def generate_episode(episode: EpisodeRequest):
    #print(EpisodeRequest.model_json_schema())

    return {
        "title": "title",
        "logline": "logline",
        "outline": [
            "outline_1",
            "outline_2",
            "outline_3",
        ],
        "script": "script"
    }