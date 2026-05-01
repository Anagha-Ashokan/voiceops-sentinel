import whisper

def load_model():
    return whisper.load_model("base")

def transcribe_audio(file_path):
    model = load_model()
    result = model.transcribe(file_path)
    return result["text"]