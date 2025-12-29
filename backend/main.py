from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import os
import uuid
import random
import pretty_midi
from pydub import AudioSegment

app = FastAPI()

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure generated folder exists
if not os.path.exists("generated"):
    os.makedirs("generated")

# Serve static files
app.mount("/static", StaticFiles(directory="generated"), name="static")

# Emotion → tempo & velocity mapping
EMOTION_TEMPO = {"happy": 140, "sad": 60, "calm": 90, "angry": 160}
EMOTION_VELOCITY = {"happy": (80, 110), "sad": (50, 80), "calm": (60, 90), "angry": (90, 127)}

# Genre → scale mapping
GENRE_SCALES = {
    "lofi": [60, 62, 64, 65, 67, 69, 71, 72],
    "classical": [60, 62, 64, 65, 67, 69, 71, 72, 74, 76],
    "jazz": [60, 62, 63, 65, 67, 70, 71, 72],
    "pop": [60, 62, 64, 65, 67, 69, 71, 72],
}

@app.post("/generate")
async def generate_music(emotion: str = "sad", genre: str = "lofi", prompt: str = ""):
    # Filenames
    midi_filename = f"{uuid.uuid4().hex}.mid"
    mp3_filename = f"{uuid.uuid4().hex}.mp3"
    midi_path = os.path.join("generated", midi_filename)
    mp3_path = os.path.join("generated", mp3_filename)

    # 1️⃣ Create MIDI
    tempo = EMOTION_TEMPO.get(emotion, 90)
    velocity_range = EMOTION_VELOCITY.get(emotion, (60, 100))
    scale = GENRE_SCALES.get(genre, GENRE_SCALES["lofi"])

    midi = pretty_midi.PrettyMIDI(initial_tempo=tempo)
    piano = pretty_midi.Instrument(program=0)  # Acoustic Grand Piano

    num_notes = 48  # generate longer sequence
    time = 0.0
    for _ in range(num_notes):
        note_number = random.choice(scale)
        duration = random.choice([0.25, 0.5, 0.75, 1.0])  # mix short and long notes
        velocity = random.randint(*velocity_range)
        note = pretty_midi.Note(velocity=velocity, pitch=note_number, start=time, end=time + duration)
        piano.notes.append(note)
        time += duration  # next note starts after current

    midi.instruments.append(piano)
    midi.write(midi_path)

    # 2️⃣ Convert MIDI → MP3
    audio_data = midi.fluidsynth(fs=44100)
    audio_segment = AudioSegment(
        audio_data.tobytes(),
        frame_rate=44100,
        sample_width=audio_data.dtype.itemsize,
        channels=1
    )
    audio_segment.export(mp3_path, format="mp3")

    # Return MP3 URL
    return JSONResponse({"midi_url": f"http://127.0.0.1:8000/static/{mp3_filename}"})
