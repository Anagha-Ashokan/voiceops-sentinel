import streamlit as st
from modules.transcribe import transcribe_audio
from modules.pii_redaction import redact_pii
from modules.intelligence import summarize_text, analyze_sentiment, extract_actions

st.set_page_config(page_title="VoiceOps Sentinel", layout="wide")

st.title("🎙️ VoiceOps Sentinel")
st.subheader("Real-Time Call Intelligence Dashboard")

uploaded_file = st.file_uploader("Upload Call Audio", type=["mp3", "wav"])


if uploaded_file is not None:
    st.audio(uploaded_file)

    if st.button("Analyze Call"):
        with st.spinner("Processing audio..."):
            
            # Step 1: Transcription
            transcript = transcribe_audio(uploaded_file)

            # Step 2: PII Redaction
            clean_text = redact_pii(transcript)

            # Step 3: Intelligence
            summary = summarize_text(clean_text)
            sentiment = analyze_sentiment(clean_text)
            actions = extract_actions(clean_text)

            # Step 4: Alerts (Sentinel Logic)
            alerts = []
            if sentiment == "negative":
                alerts.append("⚠️ Customer frustration detected")
            if "refund" in clean_text.lower():
                alerts.append("🚨 Churn risk detected")
            if "buy" in clean_text.lower():
                alerts.append("💰 Purchase intent detected")

        # Layout
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 📝 Transcript")
            st.write(clean_text)

            st.markdown("### 📋 Summary")
            st.write(summary)

        with col2:
            st.markdown("### 💬 Sentiment")
            st.success(sentiment)

            st.markdown("### 🚨 Alerts")
            for alert in alerts:
                st.error(alert)

            st.markdown("### ✅ Action Items")
            for act in actions:
                st.info(act)