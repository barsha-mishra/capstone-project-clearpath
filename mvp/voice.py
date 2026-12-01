import os
import io
from gtts import gTTS
from graph import client

# Model names as settings, so a retired model can be replaced quickly
TRANSCRIBE_MODEL = os.getenv("TRANSCRIBE_MODEL", "gpt-4o-mini-transcribe")
TTS_MODEL = os.getenv("TTS_MODEL", "gpt-4o-mini-tts")

# Language codes for the free backup voice (gTTS)
GTTS_CODES = {
    "English": "en", "German": "de", "Hindi": "hi", "Ukrainian": "uk",
    "Turkish": "tr", "Arabic": "ar", "Polish": "pl", "Romanian": "ro",
    "French": "fr", "Spanish": "es", "Chinese (Mandarin)": "zh-CN", "Japanese": "ja",
}


# Spoken question -> text
def speech_to_text(audio_file):
    result = client.audio.transcriptions.create(
        model=TRANSCRIBE_MODEL,
        file=("question.wav", audio_file.getvalue(), "audio/wav"),
    )
    return result.text


# Answer text -> spoken audio (mp3)
def text_to_speech(text, language="English"):
    text = text[:1500]  # keep it short: voice models have a length limit
    try:
        # 1st choice: OpenAI voice
        response = client.audio.speech.create(model=TTS_MODEL, voice="alloy", input=text)
        return response.content
    except Exception:
        # Backup: free gTTS voice, in the user's language
        mp3 = io.BytesIO()
        gTTS(text=text, lang=GTTS_CODES.get(language, "en")).write_to_fp(mp3)
        return mp3.getvalue()