def normalize(value, min_val, max_val):
    return max(0, min((value - min_val) / (max_val - min_val), 1))


def calculate_score(bpm, rms, brightness, flatness, duration):
    bpm_score = normalize(bpm, 60, 180)
    rms_score = normalize(rms, 0.03, 0.30)
    brightness_score = normalize(brightness, 1000, 5000)
    flatness_score = 1 - normalize(flatness, 0.01, 0.30)

    penalty = 0.9 if duration > 300 else 1

    return round(
        min(
            (bpm_score * 0.20 +
             rms_score * 0.35 +
             brightness_score * 0.25 +
             flatness_score * 0.20) * 100 * penalty,
            100
        ),
        1
    )