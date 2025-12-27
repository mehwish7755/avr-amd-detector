import time, base64, requests, statistics, uuid
URL = "http://localhost:8080"
latencies = []
for _ in range(5):
    cid = str(uuid.uuid4())
    fake_audio = base64.b64encode(b"\x00" * 32000).decode()
    requests.post(f"{URL}/stream", json={
        "uuid": cid,
        "audio_chunk": fake_audio,
        "is_final": True
    })
    res = requests.get(f"{URL}/result/{cid}").json()
    latencies.append(res["decision_time_ms"])
print("Avg:", statistics.mean(latencies), "Max:", max(latencies))
