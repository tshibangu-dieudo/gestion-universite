from notes import Note
from inscription import Inscription

def menu_notes():
    while True:
        print("\n--- Gestion des Notes ---")
        print("1 - Ajouter une note")
        print("2 - Mettre à jour une note")
        print("3 - Supprimer une note")
        print("4 - Afficher toutes les notes")
        print("0 - Quitter")

        choix = input("Faites votre choix : ")

        if choix == "1":
            # Afficher les inscriptions disponibles pour choisir l'étudiant et le cours
            inscriptions = Inscription.lister()
            if not inscriptions:
                print("Aucune inscription trouvée.")
                continue

            print("\nListe des inscriptions :")
            for i, ins in enumerate(inscriptions):
                print(f"{i+1} - Étudiant: {ins.nom_etu} {ins.prenom_etu}, Cours: {ins.intitule_cours}, Semestre: {ins.semestre}, Année: {ins.annee}")

            sel = int(input("Sélectionnez l'inscription (numéro) : ")) - 1
            if sel < 0 or sel >= len(inscriptions):
                print("Sélection invalide.")
                continue

            inscription_sel = inscriptions[sel]
            valeur = float(input("Entrez la note : "))
            note = Note(valeur, inscription_sel.id_inscri)
            note.save()
            print("Note ajoutée avec succès 👍")

        elif choix == "2":
            # Mettre à jour une note
            notes = Note.liste()
            if not notes:
                print("Aucune note enregistrée.")
                continue

            print("\nListe des notes :")
            for i, n in enumerate(notes):
                print(f"{i+1} - Étudiant: {n.nom_etu} {n.prenom_etu}, Cours: {n.intitule_cours}, Note: {n.valeur}")

            sel = int(input("Sélectionnez la note à modifier (numéro) : ")) - 1
            if sel < 0 or sel >= len(notes):
                print("Sélection invalide.")
                continue

            nouvelle_valeur = float(input("Nouvelle valeur de la note : "))
            notes[sel].update(nouvelle_valeur)
            print("Note mise à jour avec succès ✅")

        elif choix == "3":
            # Supprimer une note
            notes = Note.liste()
            if not notes:
                print("Aucune note enregistrée.")
                continue

            print("\nListe des notes :")
            for i, n in enumerate(notes):
                print(f"{i+1} - Étudiant: {n.nom_etu} {n.prenom_etu}, Cours: {n.intitule_cours}, Note: {n.valeur}")

            sel = int(input("Sélectionnez la note à supprimer (numéro) : ")) - 1
            if sel < 0 or sel >= len(notes):
                print("Sélection invalide.")
                continue

            notes[sel].supprimer()
            print("Note supprimée avec succès 🗑️")

        elif choix == "4":
            # Afficher toutes les notes
            notes = Note.liste()
            if not notes:
                print("Aucune note enregistrée.")
                continue

            print("\n--- Liste des Notes ---")
            for n in notes:
                print("------------------------")
                n.afficher()

        elif choix == "0":
            break
        else:
            print("Choix invalide, réessayez.")
