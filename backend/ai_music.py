# ai_music.py

import os
import random
from mido import Message, MidiFile, MidiTrack


def generate_melody(features: dict):
    """
    Generate a simple MIDI file based on text features
    """

    # Create output folder
    output_dir = "music"
    os.makedirs(output_dir, exist_ok=True)
    

    midi_path = os.path.join(output_dir, "output.mid")
    
    os.makedirs("generated", exist_ok=True)

    midi_path = "generated/output.mid"


    # Create MIDI
    mid = MidiFile()
    track = MidiTrack()
    mid.tracks.append(track)

    track.append(Message("program_change", program=0, time=0))

    # Basic scale (can be extended later)
    notes = [60, 62, 64, 65, 67, 69, 71]  # C major

    tempo = features.get("tempo", 80)
    note_time = int(480 * (80 / tempo))

    for _ in range(16):
        note = random.choice(notes)
        track.append(Message("note_on", note=note, velocity=64, time=0))
        track.append(Message("note_off", note=note, velocity=64, time=note_time))
    
    for _ in range(32):
        note = random.choice(notes)
        track.append(Message("note_on", note=note, velocity=64, time=120))
        track.append(Message("note_off", note=note, velocity=64, time=120))


    mid.save(midi_path)

    return midi_path




