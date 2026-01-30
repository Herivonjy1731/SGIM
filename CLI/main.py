from core.users import create_user
from core.session import login, logout, is_authenticated, get_current_user

#gestion dde menu 
def main():
    while True:
        print("\n=== MENU SGIM ===")
        print("1. Créer un utilisateur")
        print("2. Se connecter")
        print("3. Se deconnecter")
        print("4. Voir utisateur courant")
        print("5. Quitter")
        try:
            choix = int(input("choissir une option (1-5) : "))
        except ValueError:
            print("veuillez entrer un nombre.")
            continue

        if choix == 1:
            username = input("Nom d'utilisateur : ")
            password = input("Mot de passe : ")
            message = create_user(username, password)
            print(message)

        elif choix == 2:
            username = input("Nom d'utilisateur : ")
            password = input("Mot de passe : ")
            login(username, password)

        elif choix == 3:
            logout()

        elif choix == 4:
            if is_authenticated:
                user = get_current_user()
                print("utilisateur connecté :", user["username"])
            else:
                print("Aucun utilisateur connecté")
            
        elif choix == 5:
            print(" A bientot")
            break

        else:
            print("choix invalide")

if __name__ == "__main__":
    main()