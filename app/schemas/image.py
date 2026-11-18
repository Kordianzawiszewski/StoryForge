from pydantic import BaseModel, ConfigDict, Field


class SceneImagePrompt(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    scene_number: int = Field(gt=0)
    prompt: str = Field(min_length=1)
    negative_prompt: str | None = None
    characters: list[str]
    location: str = Field(min_length=1)
    style_notes: str | None = None


class EpisodeImagePlan(BaseModel):
    image_prompts: list[SceneImagePrompt] = Field(min_length=1)

class GeneratedImage(BaseModel):
    scene_number: int = Field(gt=0)
    file_path: str = Field(min_length=1)
    provider: str = Field(min_length=1)
    prompt: str = Field(min_length=1)


class EpisodeImages(BaseModel):
    images: list[GeneratedImage] = Field(min_length=1)