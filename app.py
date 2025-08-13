import os
from dotenv import load_dotenv
from story_service import OpenAIStoryGenerator

# .env Variablen laden
load_dotenv()

from auth import authenticate
from story_service import StoryService
from tts_service import TTSService
from ui import render_app

def main():
    authenticate()
    if os.getenv("STORY_GENERATOR") == "openai":
        OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY ist nicht gesetzt. Bitte in der .env Datei hinzufügen.")
        generator = OpenAIStoryGenerator(OPENAI_API_KEY)
    else:
        raise ValueError("Unknown story generator")
    story_service = StoryService(generator)
    tts_service = TTSService()
    render_app(story_service, tts_service)

if __name__ == "__main__":
    main()
