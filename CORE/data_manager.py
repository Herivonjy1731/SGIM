import json
import os 
from core.config import USERS_FILE, LOGS_FILE

#fonction interne verification si fichier n'existe pas
def _ensure_file(path, default):
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(default, f, indent=4)

#fonction chargement si fichier existe 
def load_json(path, default):
    _ensure_file(path, default)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

#fonction sauvegarder fichier 
def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
