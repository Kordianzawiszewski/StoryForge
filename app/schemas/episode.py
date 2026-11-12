from pydantic import BaseModel, ConfigDict, Field, StringConstraints
from typing import Annotated

class EpisodeRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    topic: str = Field(min_length=1)
    genre: str = Field(min_length=1)
    duration_minutes: int = Field(ge=1, le=20)
    language: str = Field(min_length=1)

class EpisodeOutline(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1)
    logline: str = Field(min_length=1)
    outline: list[Annotated[str, StringConstraints(min_length=1)]] = Field(min_length=1)

class EpisodeScript(BaseModel):
    script: str = Field(min_length=1)

class EpisodeResponse(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1)
    logline: str = Field(min_length=1)
    outline: list[Annotated[str, StringConstraints(min_length=1)]] = Field(min_length=1)
    script: str = Field(min_length=1)

