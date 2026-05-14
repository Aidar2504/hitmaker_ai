def explain_score(score, bpm, rms, brightness, flatness, silence, clipping):
    explanation = []

    # Score interpretation
    if score >= 80:
        explanation.append("🔥 High commercial potential: structure fits modern streaming standards.")
    elif score >= 60:
        explanation.append("⚠️ Moderate potential: track needs mixing/mastering improvements.")
    else:
        explanation.append("❌ Low commercial readiness: weak audio balance and structure.")

    # BPM
    if bpm < 80:
        explanation.append("🥁 Slow tempo → may fit ambient/lofi markets.")
    elif bpm > 140:
        explanation.append("⚡ High tempo → suitable for EDM / energetic genres.")

    # Brightness
    if brightness < 1800:
        explanation.append("🌑 Dark mix → lacks high-frequency presence.")
    else:
        explanation.append("✨ Bright mix → competitive streaming sound.")

    # Flatness
    if flatness > 0.15:
        explanation.append("📉 Over-compressed or noisy audio detected.")

    # Silence
    if silence > 20:
        explanation.append("⏸ Too much silence reduces engagement.")

    # Clipping
    if clipping > 1:
        explanation.append("🔴 Distortion detected (possible mastering issue).")

    return explanation