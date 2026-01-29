from data_manager import load_json
from config import USERS_FILE

#creation de fichier users.json 
users = load_json(USERS_FILE, [])
print("Utilisateurs chargés :",users)