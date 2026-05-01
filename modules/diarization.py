from pyannote.audio import Pipeline

def diarize(audio_file):
    pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization")

    diarization = pipeline(audio_file)

    for turn, _, speaker in diarization.itertracks(yield_label=True):
        print(f"{speaker}: {turn.start:.1f}s → {turn.end:.1f}s")