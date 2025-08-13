import os
import requests

class TTSService:
    def __init__(self):
        self.key = os.getenv("AZURE_SPEECH_KEY")
        self.region = os.getenv("AZURE_REGION")
        if not self.key or not self.region:
            raise ValueError("AZURE_SPEECH_KEY oder AZURE_REGION fehlt")

    def get_token(self):
        url = f"https://{self.region}.api.cognitive.microsoft.com/sts/v1.0/issueToken"
        headers = {"Ocp-Apim-Subscription-Key": self.key}
        r = requests.post(url, headers=headers)
        r.raise_for_status()
        return r.text

    def list_voices(self, token):
        url = f"https://{self.region}.tts.speech.microsoft.com/cognitiveservices/voices/list"
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.get(url, headers=headers)
        r.raise_for_status()
        return r.json()

    def synthesize_ssml_to_mp3(self, ssml, token):
        tts_url = f"https://{self.region}.tts.speech.microsoft.com/cognitiveservices/v1"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/ssml+xml",
            "X-Microsoft-OutputFormat": "audio-24khz-48kbitrate-mono-mp3",
            "User-Agent": "kids-story-app"
        }
        r = requests.post(tts_url, headers=headers, data=ssml.encode("utf-8"))
        r.raise_for_status()
        return r.content
