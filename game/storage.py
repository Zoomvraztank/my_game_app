import json
from pathlib import Path

INV_PATH = Path("inventory.json")

def save_inventory(items):
    with open(INV_PATH, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

def load_inventory():
    if not INV_PATH.exists():
        return []
    with open(INV_PATH, "r", encoding="utf-8") as f:
        return json.load(f)