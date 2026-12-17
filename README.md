# Speech-to-Text Utility

A **Streamlit web app** that turns spoken audio into text using **Azure OpenAI's transcription model**. Upload an audio file, listen to it in the browser, transcribe it with one click, and download the transcript.

## Features

- **Web interface** built with Streamlit
- **Upload audio** in WAV, MP3, M4A, MP4, MPEG or WebM format
- **Preview** the audio and see its file name and size before transcribing
- **One-click transcription** with Azure OpenAI (`gpt-4o-mini-transcribe` deployment)
- **Download** the transcript as a `.txt` file; a copy is also saved in `transcripts/`
- **Checks and clear errors:**
  - missing settings in `.env` are listed on screen before the app starts
  - audio with no detectable speech is reported instead of returning an empty transcript
  - any API failure is shown to the user and logged with full details
- **Logging** to `logs/app.log`

## How it works

```
Upload audio in the browser
          │
          ▼
Saved to audio/  ──►  speech_service.transcribe_audio()
                              │
                              ▼
                 Azure OpenAI transcription model
                              │
                              ▼
        Transcript shown on screen, saved to transcripts/, downloadable
```

## Project structure

```text
speech-to-text-utility/
├── app.py              # Streamlit page: upload, preview, transcribe, download
├── speech_service.py   # Azure OpenAI client and transcription call
├── config.py           # loads and checks settings from .env
├── requirements.txt
├── .env.example
└── .gitignore
```

The `logs/`, `audio/` and `transcripts/` folders are created automatically and are not committed.

## Tech stack

`Python` · `Streamlit` · `Azure OpenAI` · `Speech-to-text` · `python-dotenv` · `logging`

## Setup

1. Create an Azure OpenAI resource with a transcription model deployment (for example `gpt-4o-mini-transcribe`).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your own values. Never commit `.env`.
4. Run:
   ```bash
   streamlit run app.py
   ```
5. Open the link shown in the terminal, upload an audio file and click **Transcribe Audio**.

## Possible improvements

- Record audio directly in the browser instead of uploading a file
- Show word-level timestamps
- Summarise long transcripts with an LLM
