import json
import re

def make_ssml_with_pauses(voice_name: str, text: str, lang="de-DE"):
    clean_text = text.replace("\\n", "\n").replace("\\", "").strip()
    paragraphs = [p.strip() for p in clean_text.split("\n") if p.strip()]
    ssml_parts = "".join(f"<p>{p}</p><break time='500ms'/>" for p in paragraphs)
    return f"""<speak version='1.0' xml:lang='{lang}'>
      <voice xml:lang='{lang}' name='{voice_name}'>
        {ssml_parts}
      </voice>
    </speak>"""

def parse_gpt_json(content: str):
    # Entferne ```json und ``` falls vorhanden
    clean = re.sub(r"^```(?:json)?|```$", "", content.strip(), flags=re.MULTILINE).strip()
    try:
        return json.loads(clean)
    except json.JSONDecodeError:
        # Falls es trotzdem nicht klappt: Fallback
        return {"title": "Unbekannter Titel", "story": content}
