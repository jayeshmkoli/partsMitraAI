from streamlit_mic_recorder import speech_to_text
from gtts import gTTS
import tempfile


def get_voice_input(language="en"):

    text = speech_to_text(
        language=language,          # <-- Dynamic language
        start_prompt="🎤 Start Recording",
        stop_prompt="⏹ Stop Recording",
        just_once=True,
        use_container_width=True,
        key="main_voice"
    )

    return text


def text_to_speech(text, language="en"):

    tts = gTTS(
        text=text,
        lang=language,
        slow=False
    )

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    )

    tts.save(temp_file.name)

    return temp_file.name