import sounddevice as sd
import soundfile as sf
import numpy as np
import tempfile

# Configurazione audio
SAMPLE_RATE = 16000  # Hz ottimale per Whisper
CHANNELS = 1         # Mono, sufficiente per la voce

# Stato della registrazione
is_recording = False
audio_frames = []

def start_recording():
    global is_recording, audio_frames
    audio_frames = []
    is_recording = True
    print("Registrazione iniziata... parla!")

    def callback(indata, frames, time, status):
        if is_recording:
            audio_frames.append(indata.copy())

    stream = sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype='float32',
        callback=callback
    )
    stream.start()
    return stream

def stop_recording(stream):
    global is_recording
    is_recording = False
    stream.stop()
    stream.close()

    if not audio_frames:
        print("Nessun audio registrato.")
        return None

    audio_completo = np.concatenate(audio_frames, axis=0)

    tmp = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
    sf.write(tmp.name, audio_completo, SAMPLE_RATE)
    print(f"Audio salvato temporaneamente in: {tmp.name}")
    return tmp.name
