from pydantic import BaseModel

from app.schemas.episode import EpisodeResponse
from app.schemas.scene import EpisodeScenePlan


class EpisodeProject(BaseModel):
    episode: EpisodeResponse
    scene_plan: EpisodeScenePlan | None = None