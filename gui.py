import tkinter as tk
from tkinter import scrolledtext
import pyperclip

def mostra_prompt(testo):
    root = tk.Tk()
    root.title("Voice-to-Prompt")
    root.geometry("600x350")
    root.resizable(False, False)

    # Titolo
    label = tk.Label(
        root,
        text="Prompt ottimizzato — pronto da incollare",
        font=("Arial", 13, "bold"),
        pady=10
    )
    label.pack()

    # Area di testo modificabile
    text_area = scrolledtext.ScrolledText(
        root,
        wrap=tk.WORD,
        font=("Arial", 12),
        height=10
    )
    text_area.insert(tk.END, testo)
    text_area.pack(expand=True, fill="both", padx=15)

    # Bottone copia e chiudi
    def copia_e_chiudi():
        testo_finale = text_area.get("1.0", tk.END).strip()
        pyperclip.copy(testo_finale)
        root.destroy()

    btn = tk.Button(
        root,
        text="Copia e Chiudi",
        command=copia_e_chiudi,
        font=("Arial", 12, "bold"),
        bg="#1a73e8",
        fg="white",
        pady=8,
        cursor="hand2"
    )
    btn.pack(pady=15)

    root.mainloop()