def generate_ai_feedback(score, brightness, flatness, silence, clipping, duration):
    feedback = []

    if score >= 80:
        feedback.append("Strong commercial potential")
    elif score >= 60:
        feedback.append("Good base, needs polishing")
    else:
        feedback.append("Weak commercial readiness")

    if brightness < 1800:
        feedback.append("Add brightness (5–10kHz)")

    if flatness > 0.15:
        feedback.append("Too compressed/noisy")

    if silence > 20:
        feedback.append("Too much silence")

    if clipping > 1:
        feedback.append("Clipping detected")

    if duration > 240:
        feedback.append("Too long for streaming")

    return feedback