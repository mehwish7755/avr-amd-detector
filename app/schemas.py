from pydantic import BaseModel

class AudioChunk(BaseModel):
    uuid: str
    audio_chunk: str
    is_final: bool = False

class Result(BaseModel):
    uuid: str
    label: str
    confidence: float
    decision_time_ms: int
