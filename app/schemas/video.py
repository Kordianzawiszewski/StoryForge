from pydantic import BaseModel, Field

class GeneratedVideo(BaseModel):
    scene_number: int = Field(gt=0)
    file_path: str = Field(min_length=1)
    provider: str = Field(min_length=1)
    prompt: str = Field(min_length=1)

class EpisodeVideos(BaseModel):
    videos: list[GeneratedVideo] = Field(min_length=1)