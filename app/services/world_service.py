from app.providers.gemini.text import generate_structured_content
from app.schemas.episode import EpisodeResponse, EpisodeRequest
from app.schemas.scene import EpisodeScenePlan
from app.config import GEMINI_MODEL
from app.schemas.world import WorldBible


async def generate_world_bible(data: EpisodeRequest, episode: EpisodeResponse, scene_plan: EpisodeScenePlan) -> WorldBible:
    prompt = f"""
    You are a world and location consistency designer for short animated episodes.

    Your task is to analyze the completed episode and its scene plan, then create a structured world bible containing all important recurring or visually relevant locations.

    Completed episode:

    Title:
    {episode.title}

    Logline:
    {episode.logline}

    Outline:
    {episode.outline}

    Screenplay:
    {episode.script}

    Output language:
    {data.language}

    Scene plan:
    {scene_plan.model_dump_json(indent=2)}

    Requirements:

    - Identify all important locations that appear in the screenplay or scene plan.
    - Do not invent unnecessary locations.
    - Do not create duplicate locations if the same place appears in multiple scenes.
    - Merge different references to the same physical place into one consistent location when appropriate.
    - Preserve important environmental details already established in the screenplay.
    - If some visual details are missing, create a reasonable and visually consistent interpretation.
    - Each location should be visually distinct from other locations.
    - Descriptions should be useful for later image generation.
    - Focus on stable features of the location, not temporary scene-specific actions.
    - Write all textual fields in {data.language}.
    - Proper names should remain unchanged.

    For each location provide:

    1. name
       - Use a short and consistent name for the location.
       - Prefer names already used in the screenplay or scene plan.

    2. description
       - Describe the physical layout and general appearance of the location.
       - Include important architectural, environmental, and spatial details.
       - Focus on features that should remain consistent across multiple scenes.

    3. visual_style
       - Describe the overall visual character and atmosphere of the location.
       - Examples may include industrial, futuristic, abandoned, sterile, luxurious, urban, dark, minimalistic, or surreal.
       - Keep the style consistent with the story's genre and setting.

    4. important_objects
       - List important recurring objects, furniture, machinery, props, or environmental elements associated with the location.
       - Include only objects that matter visually or narratively.
       - Use an empty list if there are no important recurring objects.

    5. distinctive_features
       - Describe unique features that make the location recognizable.
       - Examples: unusual architecture, specific lighting, damaged walls, holographic displays, unique machinery, symbols, colors, or structural elements.
       - Return null if there are no meaningful distinctive features.

    6. visual_prompt
       - Create a reusable visual description of the location for later image generation.
       - Focus only on stable visual identity.
       - Include layout, visual style, important objects, and distinctive features.
       - Do not include characters.
       - Do not include scene-specific actions.
       - Do not include temporary events.
       - Do not include camera angles or shot instructions.
       - The prompt should make it easier to generate the same-looking location consistently across multiple scenes.

    Important:
    - The world bible defines the stable visual identity of recurring locations.
    - Do not turn temporary events into permanent location features.
    - Do not add explanations, comments, or analysis outside the structured output.
    - Return only the structured output matching the required schema.
    """

    world_bible = await generate_structured_content(prompt, WorldBible, GEMINI_MODEL)

    return world_bible