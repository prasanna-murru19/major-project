def classify_genre(tokens):
    if any(w in tokens for w in ["lofi", "relax", "chill", "study"]):
        return "lofi"
    if any(w in tokens for w in ["rock", "guitar", "band"]):
        return "rock"
    if any(w in tokens for w in ["hiphop", "rap", "beat"]):
        return "hiphop"
    if any(w in tokens for w in ["piano", "sad", "emotional"]):
        return "classical"
    return "ambient"
