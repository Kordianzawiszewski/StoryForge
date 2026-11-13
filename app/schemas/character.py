from pydantic import BaseModel, Field, ConfigDict

MODEL = "gemini-3.1-flash-lite"

class Character(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1)
    role: str = Field(min_length=1)
    age_or_age_range: str = Field(min_length=1)
    appearance: str = Field(min_length=1)
    clothing: str = Field(min_length=1)
    personality: str = Field(min_length=1)
    distinctive_features: str | None = None
    visual_prompt: str = Field(min_length=1)

class CharacterBible(BaseModel):
    characters: list[Character] = Field(min_length=1)