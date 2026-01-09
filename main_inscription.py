from inscription import Inscription

def menu_inscription():
    while True:
        print("\n=== MENU INSCRIPTION ===")
        print("1 - Ajouter une inscription")
        print("2 - Mettre à jour une inscription")
        print("3 - Afficher toutes les inscriptions")
        print("0 - Quitter")

        choix = input("Faites votre choix : ")

        # -----------------------
        # Ajouter une inscription
        # -----------------------
        if choix == "1":
            # 1️⃣ Lister les étudiants
            etudiants = Inscription.afficheEtudiants()
            print("\nListe des étudiants :")
            for e in etudiants:
                print(f"{e.id_etu} - {e.nom} {e.prenom}")

            id_etu = int(input("Entrez l'ID de l'étudiant : "))

            # 2️⃣ Lister les cours
            cours = Inscription.afficherCours()
            print("\nListe des cours :")
            for c in cours:
                print(f"{c.id_cours} - {c.intitule}")

            id_cours = int(input("Entrez l'ID du cours : "))

            # 3️⃣ Semestre et année
            semestre = input("Entrez le semestre : ")
            annee = input("Entrez l'année : ")

            # 4️⃣ Enregistrement
            inscription = Inscription(id_etu, id_cours, semestre, annee)
            inscription.enregistrer()
            print("✅ Inscription effectuée avec succès !")

        # -----------------------
        # Mettre à jour une inscription
        # -----------------------
        elif choix == "2":
            print("\nFonction mise à jour à implémenter...")

        # -----------------------
        # Afficher toutes les inscriptions
        # -----------------------
        elif choix == "3":
            inscriptions = Inscription.lister()
            if not inscriptions:
                print("Aucune inscription trouvée.")
            else:
                print("\nListe des inscriptions :")
                for ins in inscriptions:
                    print("-----------------------")
                    # Si tu veux tu peux créer une méthode role() dans Inscription
                    # print(f"Role : {ins.role()}")
                    ins.afficher()

        elif choix == "0":
            print("Au revoir ! 👋")
            break

        else:
            print("⚠️ Choix invalide. Veuillez réessayer.")
