from transformers import pipeline

# Load models (fixed)
summarizer = pipeline("text-generation", model="gpt2")
sentiment_analyzer = pipeline("sentiment-analysis")

def summarize_text(text):
    # simple short summary using generation
    result = summarizer("Summarize: " + text, max_length=60)
    return result[0]['generated_text']

def analyze_sentiment(text):
    return sentiment_analyzer(text)
