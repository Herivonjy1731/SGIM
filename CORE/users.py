import hashlib
from core.data_manager import load_json, save_json
from core.config import USERS_FILE

#fonction transforme mot de passe en hash (sécurisé)
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

#retourne la liste de tous les utilisateurs
def get_all_users():
    return load_json(USERS_FILE, [])

#sauvegarder la liste des utilisateurs 
def save_users(users):
    print("SAVE_USERS -- path=", USERS_FILE)
    print("SAVE_USERS -- data=", users)
    save_json(USERS_FILE, users)

#Crée un nouvel utilisateur 
def create_user(username, password, role="user"):
    users = get_all_users()
    #verifier si le username existe déjà 
    for user in users:
        if user["username"] == username:
            return False, "Uilisateur déjà existant"
        
    user_id = len(users) + 1
    new_user = {
        "id": user_id,
        "username": username,
        "password": hash_password(password),
        "role": role
    }
    users.append(new_user)
    save_users(users)
    return True, "Utilisateur créé avec succès"

#vérifie les identifiants de connexion 
def authenticate(username, password):
    users = get_all_users()
    password_hash = hash_password(password)
    
    for user in users:
        if user["username"] == username and user["password"] == password_hash:
            return True, user 
    
    return False, "Identifiants incorrects"



    