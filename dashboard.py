import streamlit as st
from speech_to_text import transcribe
from nlp_analyzer import text_risk
from voice_analyzer import voice_risk

st.title("VishGuard - Vishing Call Analyzer")
st.write("Upload an audio file to analyze for potential scam / vishing.")

# Upload audio file
uploaded_file = st.file_uploader("Choose a WAV audio file", type=["wav"])

if uploaded_file is not None:
    # Save uploaded file temporarily
    temp_file = f"temp_{uploaded_file.name}"
    with open(temp_file, "wb") as f:
        f.write(uploaded_file.read())

    st.audio(temp_file, format="audio/wav")

    # Step 1: Transcribe
    text = transcribe(temp_file)
    st.subheader("Transcribed Text")
    st.write(text)

    # Step 2: Text risk
    text_score = text_risk(text)
    st.subheader("Text Risk Score")
    st.write(text_score)

    # Step 3: Voice risk
    voice_score = voice_risk(temp_file)
    st.subheader("Voice Risk Score")
    st.write(voice_score)

    # Step 4: Final risk
    final_score = text_score + voice_score
    if final_score >= 5:
        final_risk = "HIGH RISK"
        color = "red"
    elif final_score >= 3:
        final_risk = "MEDIUM RISK"
        color = "orange"
    else:
        final_risk = "LOW RISK"
        color = "green"

    st.subheader("Final Risk Score")
    st.write(final_score)
    st.markdown(f"<h2 style='color:{color}'>{final_risk}</h2>", unsafe_allow_html=True)
