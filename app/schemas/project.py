from pydantic import BaseModel

from app.schemas.character import CharacterBible
from app.schemas.episode import EpisodeResponse
from app.schemas.image import EpisodeImagePlan, EpisodeImages
from app.schemas.reference_image import CharacterReferenceImages
from app.schemas.scene import EpisodeScenePlan
from app.schemas.video import EpisodeVideos
from app.schemas.world import WorldBible


class EpisodeProject(BaseModel):
    episode: EpisodeResponse
    scene_plan: EpisodeScenePlan | None = None
    character_bible: CharacterBible | None = None
    world_bible: WorldBible | None = None
    character_reference_images: CharacterReferenceImages | None = None
    image_plan: EpisodeImagePlan | None = None
    images: EpisodeImages | None = None
    videos: EpisodeVideos | None = None