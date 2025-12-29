from sqlalchemy import Column, Integer, String
from database import Base

class MusicGeneration(Base):
    __tablename__ = "music_generations"

    id = Column(Integer, primary_key=True, index=True)
    prompt = Column(String, nullable=False)
    status = Column(String, default="completed")
    audio_file = Column(String, nullable=True)
    midi_file = Column(String, nullable=True)
