from fastapi import FastAPI, HTTPException
from app.schemas import AudioChunk, Result
from app.stream_handler import append_audio, get_audio
from app.inference import run_inference
from app.concurrency import acquire_slot, release_slot
from app.config import AMD_TIMEOUT_MS
import time

app = FastAPI()
results = {}

@app.post("/stream")
async def stream_audio(chunk: AudioChunk):
    slot = await acquire_slot()
    if not slot:
        raise HTTPException(status_code=503, detail="NO_AVAILABLE_RESOURCES")

    append_audio(chunk.uuid, chunk.audio_chunk)

    if chunk.is_final:
        audio = get_audio(chunk.uuid)
        start = time.time()
        output = run_inference(audio, AMD_TIMEOUT_MS)
        release_slot()

        if output is None:
            results[chunk.uuid] = Result(
                uuid=chunk.uuid,
                label="NO_AVAILABLE_RESOURCES",
                confidence=0.0,
                decision_time_ms=AMD_TIMEOUT_MS
            )
        else:
            label, conf, elapsed = output
            results[chunk.uuid] = Result(
                uuid=chunk.uuid,
                label=label,
                confidence=conf,
                decision_time_ms=elapsed
            )
    return {"status": "ok"}

@app.get("/result/{uuid}")
def get_result(uuid: str):
    if uuid not in results:
        raise HTTPException(status_code=404, detail="Not ready")
    return results[uuid]
