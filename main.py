from pydub import AudioSegment
from modules.pipeline import run_pipeline
import imageio_ffmpeg
AudioSegment.converter = imageio_ffmpeg.get_ffmpeg_exe()

from modules.transcribe import transcribe_audio
from modules.intelligence import summarize_text, analyze_sentiment
from modules.pii_redaction import redact_pii

def run_pipeline(audio_file):
    print("\n[1] Transcribing...")
    transcript = transcribe_audio(audio_file)

    print("\n[2] Redacting PII...")
    clean_text = redact_pii(transcript)

    print("\n[3] Summarizing...")

    summary = summarize_text(clean_text)

    print("\n[4] Sentiment Analysis...")
    sentiment = analyze_sentiment(clean_text)

    print("\n=== FINAL OUTPUT ===")
    print("\nTranscript:\n", clean_text)
    print("\nSummary:\n", summary)
    print("\nSentiment:\n", sentiment)
    

if __name__ =="__main__":
    run_pipeline("data/sample_call.mp3")