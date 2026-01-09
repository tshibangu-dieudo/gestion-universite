# main.py
from main_faculte import menu_faculte
from main_prof import menu_prof
from main_etudiants import menu_etudiants
from main_inscription import menu_inscription
from main_notes import menu_notes
from main_cours import menu_cours
from main_niveau import menu_niveau
from connexion import connexion   # 🔐 ajout

def main():
    # ---- Connexion ----
    if not connexion():
        print("Programme arrêté.")
        return

    # ---- Menu principal ----
    while True:
        print("\n=== Bienvenue dans notre Université ===")
        print("1 - Gestion des Facultés")
        print("2 - Gestion des Professeurs")
        print("3 - Gestion des Bac")
        print("4 - Gestion des Étudiants")
        print("5 - Gestion des Inscriptions")
        print("6 - Gestion des Notes")
        print("7 - Gestion des Cours")
        print("0 - Quitter")

        choix = input("Faites votre choix : ")

        if choix == "1":
            menu_faculte()
        elif choix == "2":
            menu_prof()
        elif choix == "3":
            menu_niveau()
        elif choix == "4":
            menu_etudiants()
        elif choix == "5":
            menu_inscription()
        elif choix == "6":
            menu_notes()
        elif choix == "7":
            menu_cours()
        elif choix == "0":
            print("Merci d'avoir utilisé le système de l'université. 👋")
            break
        else:
            print("Choix invalide, réessayez.")

if __name__ == "__main__":
    main()
