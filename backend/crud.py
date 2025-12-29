from sqlalchemy.orm import Session
import models

def create_generation(db: Session, prompt: str, audio_file: str, midi_file: str):
    record = models.MusicGeneration(
        prompt=prompt,
        status="completed",
        audio_file=audio_file,
        midi_file=midi_file
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_generation(db: Session, id: int):
    return db.query(models.MusicGeneration).filter(models.MusicGeneration.id == id).first()
