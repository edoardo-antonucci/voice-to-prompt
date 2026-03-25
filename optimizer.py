import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"

SYSTEM_PROMPT = """Sei un esperto di prompt engineering.
Ricevi una trascrizione vocale grezza di un utente che vuole usare un chatbot AI.
Il testo può essere disorganizzato, avere ripetizioni, o errori di trascrizione.
Il tuo compito: riformula il testo in un prompt chiaro, specifico ed efficace.
Rispondi SOLO con il prompt ottimizzato, senza spiegazioni aggiuntive."""

def ottimizza_prompt(testo_grezzo):
    payload = {
        "model": MODEL,
        "prompt": f"Testo grezzo: {testo_grezzo}\n\nPrompt ottimizzato:",
        "system": SYSTEM_PROMPT,
        "stream": False
    }
    
    response = requests.post(OLLAMA_URL, json=payload)
    result = response.json()
    return result["response"].strip()


