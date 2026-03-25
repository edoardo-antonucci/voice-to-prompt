from faster_whisper import WhisperModel
import os

# Carica il modello una volta sola all'avvio
# "base" è un buon compromesso velocità/qualità
print("Caricamento modello Whisper...")
model = WhisperModel("base", device="cpu", compute_type="int8")
print("Modello pronto.")

def trascrivi(audio_file):
    segments, info = model.transcribe(audio_file, beam_size=5)
    testo = " ".join(segment.text for segment in segments)
    
    # Elimina il file temporaneo dopo la trascrizione
    os.remove(audio_file)
    
    return testo.strip()
