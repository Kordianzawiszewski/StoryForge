from pydantic import BaseModel, Field

class CharacterReferenceImage(BaseModel):
    character_name: str = Field(min_length=1)
    file_path: str = Field(min_length=1)
    provider: str = Field(min_length=1)
    prompt: str = Field(min_length=1)

class CharacterReferenceImages(BaseModel):
    images: list[CharacterReferenceImage] = Field(min_length=1)