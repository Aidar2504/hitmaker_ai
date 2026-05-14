import numpy as np
import librosa
import tempfile
import os
from utils.constants import MAX_AUDIO_DURATION


def load_audio(uploaded_file):
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(uploaded_file.getvalue())
            temp_path = tmp.name

        y, sr = librosa.load(temp_path, sr=None)

        if len(y) == 0:
            raise ValueError("Empty audio file")

        duration = librosa.get_duration(y=y, sr=sr)

        if duration > MAX_AUDIO_DURATION:
            raise ValueError("Audio too long")

        return y, sr, duration, temp_path

    except Exception as e:
        raise e
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


def detect_silence(y):
    silent = np.sum(np.abs(y) < 0.001)
    return round((silent / len(y)) * 100, 2)


def detect_clipping(y):
    clipped = np.sum(np.abs(y) >= 0.99)
    return round((clipped / len(y)) * 100, 2)