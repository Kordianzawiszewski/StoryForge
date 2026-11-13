from pydantic import BaseModel, ConfigDict, Field

class Location(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    visual_style: str = Field(min_length=1)
    important_objects: list[str]
    distinctive_features: str | None = None
    visual_prompt: str = Field(min_length=1)

class WorldBible(BaseModel):
    locations: list[Location] = Field(min_length=1)