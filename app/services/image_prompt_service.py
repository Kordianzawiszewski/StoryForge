from app.providers.gemini.text import generate_structured_content
from app.schemas.character import CharacterBible
from app.schemas.episode import EpisodeResponse
from app.schemas.image import EpisodeImagePlan
from app.schemas.scene import EpisodeScenePlan
from app.config import GEMINI_MODEL
from app.schemas.world import WorldBible


async def generate_image_plan(episode: EpisodeResponse, scene_plan: EpisodeScenePlan, character_bible: CharacterBible, world_bible: WorldBible) -> EpisodeImagePlan:
    prompt = f"""
    You are a visual prompt designer for animated story production.

    Your task is to create one high-quality image generation prompt for each scene of the episode.

    You must use the existing scene plan, character bible, and world bible to preserve visual consistency across all images.

    Completed episode:

    Title:
    {episode.title}

    Logline:
    {episode.logline}


    Scene plan:
    {scene_plan.model_dump_json(indent=2)}


    Character bible:
    {character_bible.model_dump_json(indent=2)}


    World bible:
    {world_bible.model_dump_json(indent=2)}


    Requirements:

    - Create exactly one SceneImagePrompt for each scene in the scene plan.
    - Keep the same scene numbers as in the scene plan.
    - Preserve the established appearance of recurring characters.
    - Preserve the established appearance of recurring locations.
    - Do not redesign characters between scenes.
    - Do not redesign locations between scenes.
    - Do not introduce new characters, objects, clothing, or environmental details unless required by the scene.
    - Use the character bible as the main source of truth for character appearance.
    - Use the world bible as the main source of truth for location appearance.
    - Use the scene plan as the main source of truth for actions and events.
    - Focus on what should be visible in a single representative image of the scene.
    - Do not attempt to describe every event that occurs during the entire scene.
    - Select the most important visual moment that represents the scene clearly.
    - Do not include dialogue or written text unless it is visually necessary.
    - Avoid text, subtitles, captions, watermarks, logos, and UI elements in generated images unless explicitly required by the story.

    For each scene provide:

    1. scene_number
       - Must match the corresponding scene number from the scene plan.

    2. prompt
       - Write the image generation prompt in English.
       - Describe the main visual moment of the scene.
       - Include the relevant characters using their established appearance from the character bible.
       - Include the location using its established visual identity from the world bible.
       - Include important props and objects required by the scene.
       - Describe relevant poses, actions, facial expressions, and spatial relationships.
       - Include atmosphere, lighting, and mood when useful.
       - Keep visual continuity with previous and later scenes.
       - Make the description specific enough for consistent image generation.
       - Do not include instructions that contradict the character bible or world bible.

    3. negative_prompt
       - Describe visual mistakes that should be avoided.
       - Examples may include:
         inconsistent character appearance,
         incorrect clothing,
         duplicate characters,
         extra limbs,
         malformed hands,
         distorted faces,
         unwanted text,
         subtitles,
         watermarks,
         incorrect location details.
       - Return null if no additional negative prompt is needed.

    4. characters
       - List the characters that should be visible in the generated image.
       - Use the same character names as in the character bible.
       - Use an empty list if no character should be visible.

    5. location
       - Use the appropriate location name from the world bible whenever possible.
       - Do not create an alternative name for the same location unnecessarily.

    6. style_notes
       - Add short visual notes that should remain consistent for this scene.
       - These may describe mood, lighting, visual atmosphere, or composition.
       - Do not repeat the entire prompt.
       - Return null if no additional notes are needed.

    Important:
    - The output is a production plan for later image generation.
    - Character and location consistency is more important than adding unnecessary detail.
    - Every image should look like it belongs to the same animated episode.
    - Prompts must be written in English even if the screenplay is written in another language.
    - Do not add explanations, analysis, or comments outside the structured output.
    - Return only the structured output matching the required schema.
    """

    image_plan = await generate_structured_content(prompt, EpisodeImagePlan, GEMINI_MODEL)

    return image_plan