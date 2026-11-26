import base64
from pathlib import Path

from google import genai

from app.config import GEMINI_MODEL_VIDEO
from app.schemas.video import GeneratedVideo

client = genai.Client(http_options={"api_version": "v1beta"})

def generate_video_gemini(scene_number: int, image_path: str, prompt: str, episode_output_dir: Path) -> GeneratedVideo:
    output_dir = episode_output_dir / "videos" / "scenes"
    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / f"scene_{scene_number}.mp4"

    with open(image_path, "rb") as image_file:
        image_bytes = image_file.read()

    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

    interaction = client.interactions.create(
        model=GEMINI_MODEL_VIDEO,
        input=[
            {
                "type": "image",
                "data": image_base64,
                "mime_type": "image/png"
            },
            {
                "type": "text",
                "text": prompt
            }
        ],
        response_format={
            "type": "video"
        }
    )

    video_bytes = base64.b64decode(interaction.output_video.data)

    with open(file_path, "wb") as video_file:
        video_file.write(video_bytes)

    return GeneratedVideo(
        scene_number=scene_number,
        file_path=str(file_path),
        provider="gemini",
        prompt=prompt
    )