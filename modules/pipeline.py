def run_pipeline(audio_file):
    from modules.transcribe import transcribe_audio
    from modules.pii_redaction import redact_pii
    from modules.intelligence import summarize_text, analyze_sentiment

    transcript = transcribe_audio(audio_file)
    clean_text = redact_pii(transcript)
    summary = summarize_text(clean_text)
    sentiment = analyze_sentiment(clean_text)

    return {
        "transcript": clean_text,
        "summary": summary,
        "sentiment": sentiment
    }