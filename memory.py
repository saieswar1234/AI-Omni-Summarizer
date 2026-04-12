import json
from pathlib import Path

FILE = Path(__file__).with_name("memory.json")

def save_memory(input_text, summary):
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        data = []

    data.append({"input": input_text, "summary": summary})

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def load_memory():
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []
