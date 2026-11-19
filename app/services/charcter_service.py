from app.providers.gemini.text import generate_structured_content
from app.schemas.character import CharacterBible
from app.schemas.episode import EpisodeResponse, EpisodeRequest
from app.schemas.scene import EpisodeScenePlan
from app.config import GEMINI_MODEL

async def generate_character_bible(data: EpisodeRequest, episode: EpisodeResponse, scene_plan: EpisodeScenePlan) -> CharacterBible:
    prompt = f"""
    You are a character consistency designer for short animated episodes.

    Your task is to analyze the completed episode and its scene plan, then create a structured character bible for all important characters that appear in the story.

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

    - Identify all important named or recurring characters that appear in the screenplay or scene plan.
    - Do not invent additional characters.
    - Do not change character roles, motivations, or story events.
    - If some visual information is not explicitly stated in the screenplay, create a reasonable and visually consistent interpretation.
    - Keep each character visually distinct from the others.
    - Character descriptions should be suitable for later image generation.
    - Maintain consistency with the character's role, personality, age, and actions in the story.
    - Do not include temporary background characters unless they are relevant to the story.
    - Do not include the same character more than once.
    - Write all textual fields in {data.language}.
    - Character names and proper names should remain unchanged.

    For each character provide:

    1. name
       - The character's name or clear identifier used in the story.

    2. role
       - Their narrative role, for example: protagonist, antagonist, supporting character, police officer, stranger.

    3. age_or_age_range
       - Use the age stated in the story if available.
       - Otherwise estimate a reasonable age range based on the screenplay.

    4. appearance
       - Describe the character's physical appearance.
       - Include relevant details such as hair, face, body type, skin appearance, and general visual impression.
       - Keep the description concise but specific enough for consistent image generation.

    5. clothing
       - Describe the character's typical clothing in this episode.
       - Preserve clothing mentioned in the screenplay.
       - If clothing is not specified, choose something appropriate to the character and setting.

    6. personality
       - Briefly describe the character's personality and behavioral traits based on the screenplay.

    7. distinctive_features
       - Include visually distinctive features such as scars, glasses, tattoos, unusual hairstyle, accessories, or other recognizable traits.
       - Return null if there are no meaningful distinctive features.

    8. visual_prompt
       - Create a reusable visual description of the character for image generation.
       - Focus only on the character's stable visual identity.
       - Include appearance, clothing, age, and distinctive features.
       - Do not include scene-specific actions, locations, camera angles, lighting, or temporary emotions.
       - The prompt should make it easier to generate the same-looking character consistently across multiple scenes.

    Important:
    - The character bible defines the stable identity of each character.
    - Do not describe scene-specific changes unless they permanently affect the character.
    - Do not add explanations, comments, or analysis outside the structured output.
    - Return only the structured output matching the required schema.
    """

    characters = await generate_structured_content(prompt, CharacterBible, GEMINI_MODEL)

    return characters