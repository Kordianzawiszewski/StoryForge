from pydantic import BaseModel, ConfigDict, Field

class Scene(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    number: int = Field(gt=0)
    location: str = Field(min_length=1)
    time_of_day: str = Field(min_length=1)
    characters: list[str]
    visual_description: str = Field(min_length=1)
    dialogue_or_narration: str
    estimated_duration_seconds: int = Field(gt=0)
    audio_cues: str

class EpisodeScenePlan(BaseModel):
    scenes: list[Scene] = Field(min_length=1)