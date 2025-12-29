from pydantic import BaseModel

class TextRequest(BaseModel):
    prompt: str


class GenerateRequest(BaseModel):
    prompt: str


class GenerateResponse(BaseModel):
    id: int
    prompt: str
    status: str
    audio_file: str | None
    midi_file: str | None

    class Config:
        from_attributes = True
