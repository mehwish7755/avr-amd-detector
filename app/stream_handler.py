import base64
from collections import defaultdict

audio_buffers = defaultdict(bytearray)

def append_audio(uuid: str, chunk_b64: str):
    audio = base64.b64decode(chunk_b64)
    audio_buffers[uuid].extend(audio)

def get_audio(uuid: str):
    return audio_buffers.pop(uuid, None)
