import os
from openai import AzureOpenAI

from config import (
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_API_VERSION,
    AZURE_OPENAI_DEPLOYMENT_NAME,
)


def create_client():
    return AzureOpenAI(
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
    )


def transcribe_audio(audio_path):
    if not os.path.exists(audio_path):
        raise FileNotFoundError("Audio file was not found.")

    client = create_client()

    with open(audio_path, "rb") as audio_file:
        result = client.audio.transcriptions.create(
            model=AZURE_OPENAI_DEPLOYMENT_NAME,
            file=audio_file,
        )

    transcript = result.text.strip()

    if not transcript:
        raise ValueError("No speech was detected in the audio.")

    return transcript