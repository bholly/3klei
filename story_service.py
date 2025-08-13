import os
import re
import json
from openai import OpenAI
from utils import parse_gpt_json

from abc import ABC, abstractmethod
from typing import Dict

class StoryGenerator(ABC):
    @abstractmethod
    def generate_story(self, world_description: str, characters: str, keywords: str,
                       tone: str, age: int, info: str, length_words: int) -> Dict[str, str]:
        """Return a dict with keys 'title' and 'story'."""
        pass

class OpenAIStoryGenerator(StoryGenerator):
    """Generates stories using OpenAI's GPT-4o-mini model."""

    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def generate_story(self, world_description, characters, keywords, tone, age, info, length_words):
        prompt = f"""
        Schreibe für Kinder (ca. 5-{age} Jahre) eine kurze Geschichte (Titel + Text) in folgender Welt:
        {world_description}
        Hauptcharaktere: {characters}
        Schlagworte: {keywords}
        Ton: {tone}
        Info: {info}
        Länge: ca. {length_words} Wörter.
        Es müssen nicht alle Charaktere in der Geschichte vorkommen, du kannst auch neue Waldbewohner hinzufügen.
        Nutze einfache Sätze und füge am Ende eine kurze Moral hinzu.
        Antworte als JSON mit den Feldern: title, story.
        """
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.8
        )
        try:
            return parse_gpt_json(resp.choices[0].message.content)
        except json.JSONDecodeError:
            return {"title": "Unbekannter Titel", "story": resp.choices[0].message.content}
        
class StoryService:
    def __init__(self, generator: StoryGenerator):
        self.generator = generator

    def create_story(self, world, characters, keywords, tone, age, info, length_words) -> Dict[str, str]:
        return self.generator.generate_story(world, characters, keywords, tone, age, info, length_words)
