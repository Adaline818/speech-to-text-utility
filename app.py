import os
import logging
import streamlit as st

from config import validate_config
from speech_service import transcribe_audio


# -----------------------------
# Logging setup
# -----------------------------
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# -----------------------------
# Streamlit page
# -----------------------------
st.set_page_config(
    page_title="Speech-to-Text",
    page_icon="🎙️",
    layout="centered"
)

st.title("🎙️ Speech-to-Text Utility")
st.write("Upload an audio file and convert speech into text using Azure OpenAI.")


# -----------------------------
# Configuration validation
# -----------------------------
try:
    validate_config()
except ValueError as error:
    st.error(str(error))
    st.stop()


# -----------------------------
# Audio upload
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload an audio file",
    type=["wav", "mp3", "m4a", "mp4", "mpeg", "webm"]
)


if uploaded_file is not None:

    st.audio(
        uploaded_file,
        format=uploaded_file.type
    )

    st.write(f"**File:** {uploaded_file.name}")
    st.write(f"**Size:** {uploaded_file.size / 1024:.2f} KB")

    if st.button("🎯 Transcribe Audio"):

        try:
            os.makedirs("audio", exist_ok=True)
            os.makedirs("transcripts", exist_ok=True)

            audio_path = os.path.join(
                "audio",
                uploaded_file.name
            )

            with open(audio_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

            logger.info(
                "Transcription started: %s",
                uploaded_file.name
            )

            with st.spinner("Converting speech to text..."):
                transcript = transcribe_audio(audio_path)

            logger.info(
                "Transcription completed successfully: %s",
                uploaded_file.name
            )

            st.success("Transcription completed!")

            st.subheader("📝 Transcript")

            st.text_area(
                "Generated Text",
                transcript,
                height=200
            )

            # Save transcript
            transcript_name = os.path.splitext(
                uploaded_file.name
            )[0] + ".txt"

            transcript_path = os.path.join(
                "transcripts",
                transcript_name
            )

            with open(
                transcript_path,
                "w",
                encoding="utf-8"
            ) as file:
                file.write(transcript)

            st.download_button(
                label="⬇️ Download Transcript",
                data=transcript,
                file_name=transcript_name,
                mime="text/plain"
            )

        except Exception as error:

            logger.exception(
                "Transcription failed: %s",
                uploaded_file.name
            )

            st.error(
                f"Transcription failed: {error}"
            )