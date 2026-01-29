from core.users import get_all_users, hash_password

#vérifie les identifiants de connexion 
def authenticate(username, password):
    users = get_all_users()
    password_hash = hash_password(password)
    
    for user in users:
        if user["username"] == username and user["password"] == password_hash:
            return True, user 
    
    return False, "Identifiants incorrects"
