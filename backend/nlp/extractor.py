from .preprocess import preprocess_text
from .emotion import detect_emotion
from .genre import classify_genre

def extract_music_features(prompt: str):
    tokens = preprocess_text(prompt)
    emotion = detect_emotion(prompt)
    genre = classify_genre(tokens)

    # map emotion → tempo & scale
    tempo_map = {
        "sadness": 60,
        "joy": 120,
        "anger": 140,
        "fear": 70,
        "neutral": 90
    }

    scale_map = {
        "sadness": "minor",
        "joy": "major",
        "anger": "minor",
        "fear": "minor",
        "neutral": "major"
    }

    # choose instrument
    if "piano" in tokens or emotion == "sadness":
        instrument = "piano"
    elif "guitar" in tokens:
        instrument = "guitar"
    else:
        instrument = "pads"

    features = {
        "emotion": emotion,
        "genre": genre,
        "tempo": tempo_map.get(emotion, 90),
        "scale": scale_map.get(emotion, "major"),
        "instrument": instrument
    }
    return features
