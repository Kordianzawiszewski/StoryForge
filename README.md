# StoryForge

AI-powered pipeline for generating short animated story prototypes.

## What it does

StoryForge takes a story idea and automatically generates:

1. story outline
2. screenplay
3. scene plan
4. character bible
5. world bible
6. character reference images
7. scene images
8. short image-to-video scene clips

The project uses FastAPI, Pydantic and Google Gemini APIs.

## Current status

MVP / proof of concept.

The pipeline works end-to-end for generating structured story data, consistent character references, scene images and short video clips.

The project is currently not intended to generate production-ready full movies.

## Tech stack

- Python
- FastAPI
- Pydantic
- Google Gemini API
- Gemini image generation
- Gemini Omni image-to-video

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Copy:

```text
.env.example
```

to:

```text
.env
```

and add your Gemini API key.

Run the application:

```powershell
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Pipeline

```text
EpisodeRequest
→ Outline
→ Script
→ ScenePlan
→ CharacterBible
→ WorldBible
→ Character References
→ ImagePlan
→ Scene Images
→ Scene Videos
```

## Limitations

- generated video clips are expensive to iterate on
- scene continuity is not perfect
- video generation is limited to short clips
- no final movie assembly yet
- no TTS / sound / music pipeline yet
- no persistent database
- no frontend

## Future ideas

- TTS and dialogue generation
- sound effects and music
- automatic video assembly
- persistent projects
- frontend