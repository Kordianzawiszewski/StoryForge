import asyncio

from app.schemas.episode import EpisodeResponse
from app.services.scene_service import generate_scenes


async def main():
    episode = EpisodeResponse(
        title="Test",
        logline="Testowa historia.",
        outline=[
            "Bohater znajduje tajemniczy przedmiot.",
            "Odkrywa jego działanie.",
            "Musi podjąć decyzję."
        ],
        script="""
        SCENA 1. MAGAZYN - NOC
        
        Adam wchodzi do ciemnego magazynu. Na stole znajduje dziwne urządzenie.
        
        ADAM
        Co to jest?
        
        Urządzenie zaczyna świecić.
        
        SCENA 2. MAGAZYN - NOC
        
        Adam dotyka urządzenia. Światła gasną.
        Słychać metaliczny dźwięk.
        """
    )

    scene_plan = await generate_scenes(episode)

    print(scene_plan)


asyncio.run(main())