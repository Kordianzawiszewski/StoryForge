from datetime import datetime
from pathlib import Path


def create_episode_output_dir() -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    episode_dir = Path("generated_episodes") / timestamp
    episode_dir.mkdir(parents=True, exist_ok=True)

    return episode_dir