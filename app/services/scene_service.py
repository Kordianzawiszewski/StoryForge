from app.providers.gemini.text import generate_structured_content
from app.schemas.episode import EpisodeResponse, EpisodeRequest
from app.schemas.scene import EpisodeScenePlan
from app.config import GEMINI_MODEL

async def generate_scenes(data: EpisodeRequest, episode: EpisodeResponse) -> EpisodeScenePlan:
    prompt = f"""
    You are a production scene planner for short animated episodes.

    Your task is to convert the completed screenplay below into a structured scene plan for later image generation, voice generation, sound design, and video assembly.

    Completed screenplay:
    {episode.script}

    Additional episode information:
    Title: {episode.title}
    Logline: {episode.logline}
    Outline: {episode.outline}
    Output language: {data.language}

    Requirements:
    - Do not rewrite or change the story.
    - Do not add new plot points, characters, locations, or major events that are not present in the screenplay.
    - Preserve the original order of events.
    - Divide the screenplay into clear production scenes.
    - Each scene should represent one coherent visual situation, location, or important change in action.
    - Do not create scenes that are unnecessarily short unless the screenplay clearly requires a separate scene.
    - Do not merge events that happen in clearly different locations or times.
    - Write all textual fields in {data.language}.
    - Character names and proper names should remain unchanged.

    For each scene provide:

    1. number
       - Sequential scene number starting from 1.

    2. location
       - The place where the scene happens.
       - Keep the name short and clear.

    3. time_of_day
       - For example: morning, day, evening, night, unknown.

    4. characters
       - List only characters who are physically present in the scene.
       - Use an empty list if no characters are present.

    5. visual_description
       - Describe what should be visible on screen.
       - Include important actions, environment, objects, character behavior, and visual changes.
       - Focus on information useful for later image or video generation.
       - Do not describe camera settings unless necessary.

    6. dialogue_or_narration
       - Include dialogue and narration belonging to this scene.
       - Preserve the meaning of the original screenplay.
       - Do not invent additional dialogue.
       - If there is no dialogue or narration, return an empty string.

    7. estimated_duration_seconds
       - Estimate how long the scene should last.
       - Use a positive integer.
       - Base the estimate on the amount of dialogue, action, and visual content.

    8. audio_cues
       - Describe relevant non-dialogue sounds such as ambience, alarms, footsteps, machinery, wind, impacts, music cues, or silence.
       - Use an empty string if no specific audio cue is needed.

    Important:
    - The scene plan is a technical production representation of the screenplay, not a new screenplay.
    - Keep all important screenplay content.
    - Do not summarize away important actions or dialogue.
    - Maintain continuity between scenes.
    - Return only the structured output matching the required schema.
    """

    scene_plan = await generate_structured_content(prompt, EpisodeScenePlan, GEMINI_MODEL)

    return scene_plan