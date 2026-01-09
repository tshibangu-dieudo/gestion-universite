from cours import Cours
from cours import Prof
from cours import Classe
def menu_cours():
    while True:
        print("\n--- Gestion des Cours ---")
        print("1 - Ajouter un cours")
        print("2 - Afficher tous les cours")
        print("0 - Retour au menu principal")

        choix = input("Faites votre choix : ")

        if choix == "1":
            intitule = input("Intitulé du cours : ").upper()
            volume = int(input("Volume horaire : "))

            # Affichage des professeurs disponibles
            profs = Prof.liste_prof()
            print("\n--- Liste des Professeurs ---")
            for p in profs:
                print(f"{p['id_prof']} - {p['nom']} {p['prenom']}")
            id_prof = int(input("Choisir l'ID du professeur : "))

            # Affichage des classes disponibles
            classes = Classe.liste_classe()
            print("\n--- Liste des Classes ---")
            for cl in classes:
                print(f"{cl['id_classe']} - {cl['nom_classe']}")
            id_classe = int(input("Choisir l'ID de la classe : "))

            cours = Cours(intitule, volume, id_prof, id_classe)
            cours.save()
            print("Cours ajouté avec succès 👍")

        elif choix == "2":
            liste = Cours.liste()
            if not liste:
                print("Aucun cours enregistré.")
            else:
                print("\n--- Liste des Cours ---")
                for c in liste:
                    print("---------------")
                    c.affiche()

        elif choix == "0":
            break

        else:
            print("Choix invalide, réessayez.")
