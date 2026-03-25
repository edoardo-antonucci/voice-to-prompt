import threading
import queue
import pyperclip
from pynput import keyboard
from recorder import start_recording, stop_recording
from transcriber import trascrivi
from optimizer import ottimizza_prompt
from gui import mostra_prompt

# Stato del sistema
is_recording = False
stream = None
lock = threading.Lock()
prompt_queue = queue.Queue()

def processa_audio(audio_file):
    print("Trascrizione in corso...")
    testo = trascrivi(audio_file)
    print(f"Trascritto: {testo}")

    print("Ottimizzazione in corso...")
    prompt = ottimizza_prompt(testo)
    print(f"Prompt ottimizzato: {prompt}")

    # Metti il prompt nella queue invece di aprire la finestra direttamente
    prompt_queue.put(prompt)

def on_press(key):
    global is_recording, stream

    with lock:
        if not hasattr(on_press, 'current_keys'):
            on_press.current_keys = set()

        on_press.current_keys.add(key)

        HOTKEY = {keyboard.Key.cmd, keyboard.Key.shift, keyboard.KeyCode.from_char('1')}

        if all(k in on_press.current_keys for k in HOTKEY):
            if not is_recording:
                is_recording = True
                stream = start_recording()
            else:
                is_recording = False
                audio_file = stop_recording(stream)
                if audio_file:
                    t = threading.Thread(target=processa_audio, args=(audio_file,))
                    t.daemon = True
                    t.start()

def on_release(key):
    if hasattr(on_press, 'current_keys'):
        on_press.current_keys.discard(key)

print("Caricamento completato.")
print("Premi Cmd+Shift+1 per iniziare a registrare.")
print("Premi di nuovo Cmd+Shift+1 per fermare e processare.")

# Avvia il listener in un thread separato
listener = keyboard.Listener(on_press=on_press, on_release=on_release)
listener.daemon = True
listener.start()

# Il thread principale controlla la queue e apre la GUI
while True:
    try:
        prompt = prompt_queue.get(timeout=0.1)
        mostra_prompt(prompt)
    except queue.Empty:
        continue    