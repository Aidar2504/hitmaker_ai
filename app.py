import os
import streamlit as st

from db.database import init_db, save_log, get_history
from ml.model import load_or_train_model
from core.audio import load_audio, detect_silence, detect_clipping
from core.features import extract_features
from core.scoring import calculate_score
from core.feedback import generate_ai_feedback
from core.explainer import explain_score
from core.report import generate_report


# =========================
# STREAMLIT CONFIG FIRST
# =========================
st.set_page_config(
    page_title="HitMaker AI Pro",
    layout="wide"
)

# =========================
# INIT
# =========================
init_db()
model = load_or_train_model()

st.title("🎵 HitMaker AI Pro")
st.caption(
    "AI system for evaluating commercial potential of music using DSP + ML"
)

# session state → чтобы не спамить историю
if "last_file_name" not in st.session_state:
    st.session_state.last_file_name = None

# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.header("Upload Track")

    file = st.file_uploader(
        "Upload audio file",
        type=["mp3", "wav"]
    )

    st.divider()

    st.subheader("Recent Analysis History")
    st.dataframe(
        get_history(),
        width="stretch"
    )

# =========================
# MAIN FLOW
# =========================
if file is None:
    st.info("Upload a track to begin AI analysis.")
    st.stop()

try:
    with st.spinner("AI is analyzing your track..."):

        # Load audio
        y, sr, duration, path = load_audio(file)

        # Feature extraction
        bpm, rms, brightness, flatness = extract_features(y, sr)

        # Audio diagnostics
        silence = detect_silence(y)
        clipping = detect_clipping(y)

        # ML prediction
        features = [[
            bpm,
            rms,
            brightness,
            flatness
        ]]

        genre = model.predict(features)[0]

        confidence = (
            max(model.predict_proba(features)[0]) * 100
        )

        # Commercial score
        score = calculate_score(
            bpm,
            rms,
            brightness,
            flatness,
            duration
        )

        # AI feedback
        feedback = generate_ai_feedback(
            score,
            brightness,
            flatness,
            silence,
            clipping,
            duration
        )

        # Save once only
        if st.session_state.last_file_name != file.name:
            save_log(file.name, genre, score)
            st.session_state.last_file_name = file.name

    # =========================
    # METRICS
    # =========================
    st.subheader("Core Metrics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Commercial Score", f"{score}%")
    c2.metric("Predicted Genre", genre)
    c3.metric("AI Confidence", f"{confidence:.1f}%")
    c4.metric("BPM", bpm)

    # =========================
    # FEEDBACK
    # =========================
    st.subheader("🤖 AI Producer Feedback")

    for item in feedback:
        st.write(f"• {item}")

    # =========================
    # EXPLANATION
    # =========================
    st.subheader("🧠 Why this score?")

    explanation = explain_score(
        score,
        bpm,
        rms,
        brightness,
        flatness,
        silence,
        clipping
    )

    for item in explanation:
        st.write(f"• {item}")

    # =========================
    # AUDIO HEALTH
    # =========================
    st.subheader("Audio Diagnostics")

    h1, h2 = st.columns(2)

    h1.metric(
        "Silence %",
        f"{silence}%"
    )

    h2.metric(
        "Clipping %",
        f"{clipping}%"
    )

    # =========================
    # AUDIO PLAYER
    # =========================
    st.subheader("Track Preview")
    st.audio(file)

    # =========================
    # PDF EXPORT
    # =========================
    st.subheader("Export Report")

    if st.button("Generate Report"):

        report_path = generate_report(
            file.name,
            score,
            genre,
            bpm,
            rms,
            brightness,
            flatness
        )

        with open(report_path, "rb") as pdf_file:
            st.download_button(
                label="⬇ Download PDF Report",
                data=pdf_file,
                file_name=os.path.basename(report_path),
                mime="application/pdf"
            )

        st.success("Report generated successfully.")

    # cleanup temp file
    if os.path.exists(path):
        os.remove(path)

except Exception as e:
    st.error(f"Analysis failed: {str(e)}")