from pydub import AudioSegment
import whisper

def split_audio(file_path, chunk_length_ms=30000):
    audio = AudioSegment.from_file(file_path)
    chunks = []

    for i in range(0, len(audio), chunk_length_ms):
        chunk = audio[i:i+chunk_length_ms]
        chunk_name = f"chunk_{i}.wav"
        chunk.export(chunk_name, format="wav")
        chunks.append(chunk_name)

    return chunks

def transcribe_chunks(file_path):
    model = whisper.load_model("base")
    chunks = split_audio(file_path)

    full_text = ""

    for chunk in chunks:
        result = model.transcribe(chunk)
        full_text += result["text"] + " "

    return full_text