import pretty_midi
import os
import uuid

OUTPUT_DIR = "generated_music"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_midi(features: dict):
    midi = pretty_midi.PrettyMIDI()
    instrument = pretty_midi.Instrument(program=0)

    tempo = features.get("tempo", 120)
    scale = features.get("scale", "C_major")

    pitches = [60, 62, 64, 67, 69]  # C major
    start = 0.0

    for pitch in pitches:
        note = pretty_midi.Note(
            velocity=100,
            pitch=pitch,
            start=start,
            end=start + 0.5
        )
        instrument.notes.append(note)
        start += 0.5

    midi.instruments.append(instrument)

    filename = f"{uuid.uuid4()}.mid"
    path = os.path.join(OUTPUT_DIR, filename)
    midi.write(path)

    return path
