import json
from pathlib import Path

DATA_PATH = Path(__file__).parents[1] / "data" / "tanzil.json"

def load_tanzil():
    try:
        with open(DATA_PATH, 'r', encoding='utf8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

TANZIL = load_tanzil()

def complete_aya(partial: str):
    p = partial.strip()
    if not p:
        return None
    # naive search: exact substring match or startswith
    for item in TANZIL:
        if p in item.get('text',''):
            return item
    return None
