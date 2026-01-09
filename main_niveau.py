from faculte import Faculte
from niveau import Niveau

def menu_niveau():
    while True:
        print("\n1 - Ajouter un niveau")
        print("2 - Afficher tous les niveaux")
        print("0 - Retour au menu principal")

        choix = input("Faites votre choix : ")

        if choix == "1":
            # Afficher d'abord toutes les facultés pour choisir l'ID
            print("\n--- Facultés disponibles ---")
            Faculte.lister_bd()
            id_fac = int(input("Choisissez l'ID de la faculté : "))

            nom_classe = input("Nom de la classe (ex: Bac 1) : ").upper()
            niveau = int(input("Niveau (1, 2, 3...) : "))

            nv = Niveau(nom_classe, niveau, id_fac)
            nv.enregistre()
            print("Niveau ajouté avec succès 👍")

        elif choix == "2":
            Niveau.afficher_tous()

        elif choix == "0":
            break
        else:
            print("Choix invalide, réessayez.")
