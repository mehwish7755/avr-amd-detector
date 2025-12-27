import base64, requests
URL = "http://localhost:8080"
uuid = "test-call-1"
fake_audio = base64.b64encode(b"\x00" * 32000).decode()

requests.post(f"{URL}/stream", json={
    "uuid": uuid,
    "audio_chunk": fake_audio,
    "is_final": True
})

print(requests.get(f"{URL}/result/{uuid}").json())
