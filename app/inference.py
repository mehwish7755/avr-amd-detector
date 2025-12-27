import time
import numpy as np
import tensorflow as tf
import tensorflow_hub as hub

yamnet_model = hub.load("https://tfhub.dev/google/yamnet/1")

def pcm8k_to_float32(pcm_bytes: bytes):
    audio = np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32)
    audio /= 32768.0
    return audio

def run_inference(audio_bytes: bytes, timeout_ms: int):
    start = time.time()
    waveform = pcm8k_to_float32(audio_bytes)
    waveform_16k = tf.signal.resample(waveform, int(len(waveform) * 2))
    scores, embeddings, spectrogram = yamnet_model(waveform_16k)
    mean_embedding = tf.reduce_mean(embeddings, axis=0).numpy()
    energy = np.linalg.norm(mean_embedding)
    confidence = min(energy / 10.0, 0.99)
    label = "AMD" if confidence > 0.6 else "HUMAN"
    elapsed = int((time.time() - start) * 1000)
    if elapsed > timeout_ms:
        return None
    return label, float(confidence), elapsed
