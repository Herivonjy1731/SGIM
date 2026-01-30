from core.auth import authenticate

current_user = None

#fonction login 
def login(username, password):
    global current_user
    user = authenticate(username, password)

    print("DEBUG authenticate returne :", user)

    if user is not None:
        current_user = user
        print("DEBUG current_user = ", current_user)
        print("connecté avec succès")
        return True
    else:
        print("Identifiants incorrects")
        return False
    
#fonction logout 
def logout():
    global current_user
    if current_user:
        current_user = None
        print("Déconnecté")
    else:
        print("Aucun utilisateurs connecté")

#fonction athentificated 
def is_authenticated():
    return current_user is not None

#fonction get_session 
def get_current_user():
    return current_user 