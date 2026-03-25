from pynput import keyboard

# Combinazione scelta: Cmd + Shift + V
HOTKEY = {keyboard.Key.cmd, keyboard.Key.shift, keyboard.KeyCode.from_char('1')}
current_keys = set()

def on_press(key):
    current_keys.add(key)
    if all(k in current_keys for k in HOTKEY):
        print("Hotkey premuta! Avvio registrazione...")

def on_release(key):
    current_keys.discard(key)

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    print("In ascolto... premi Cmd + Shift + 1")
    listener.join()