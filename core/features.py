import numpy as np
import librosa

def extract_features(y, sr):
    # 1. Извлекаем темпо (BPM)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr, units='time')
    bpm = float(np.atleast_1d(tempo)[0])  # работает и со скаляром, и с массивом

    # Коррекция темпа
    if bpm < 70:
        bpm *= 2
    elif bpm > 190:
        bpm /= 2

    # 2. Остальные характеристики
    rms = np.mean(librosa.feature.rms(y=y))
    brightness = np.mean(librosa.feature.spectral_centroid(y=y, sr=sr))
    flatness = np.mean(librosa.feature.spectral_flatness(y=y))

    return int(bpm), float(rms), float(brightness), float(flatness)