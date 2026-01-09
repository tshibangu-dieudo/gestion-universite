from bd import executer_requete

class Note:
    def __init__(self, valeur, id_inscri, id_note=None):
        self.valeur = valeur
        self.id_inscri = id_inscri
        self.id_note = id_note

        # Attributs pour affichage
        self.nom_etu = None
        self.prenom_etu = None
        self.intitule_cours = None

    # Affichage lisible
    def afficher(self):
        print(f"ID Note : {self.id_note}")
        print(f"Étudiant : {self.nom_etu} {self.prenom_etu}")
        print(f"Cours : {self.intitule_cours}")
        print(f"Valeur : {self.valeur}")

    # Enregistrement dans la BD
    def save(self):
        sql = """
        INSERT INTO notes (valeur, id_inscri) VALUES (%s, %s)
        """
        valeurs = (self.valeur, self.id_inscri)
        executer_requete(sql, valeurs)

    # Lister toutes les notes avec infos étudiant + cours
    @staticmethod
    def liste():
        sql = """
        SELECT n.id_notes, n.valeur, i.id_inscri, e.nom, e.prenom, c.intitule
        FROM notes n
        JOIN inscription i ON n.id_inscri = i.id_inscri
        JOIN etudiants e ON i.id_etu = e.id_etu
        JOIN cours c ON i.id_cours = c.id_cours
        """
        resultat = executer_requete(sql)
        notes = []
        for ligne in resultat:
            note = Note(
                valeur=ligne[1],
                id_inscri=ligne[2],
                id_note=ligne[0]
            )
            # Infos pour affichage
            note.nom_etu = ligne[3]
            note.prenom_etu = ligne[4]
            note.intitule_cours = ligne[5]
            notes.append(note)
        return notes

    # Rechercher une note par ID
    @staticmethod
    def rechercher(id_note):
        sql = """
        SELECT n.id_notes, n.valeur, i.id_inscri, e.nom, e.prenom, c.intitule
        FROM notes n
        JOIN inscription i ON n.id_inscri = i.id_inscri
        JOIN etudiants e ON i.id_etu = e.id_etu
        JOIN cours c ON i.id_cours = c.id_cours
        WHERE n.id_notes = %s
        """
        resultat = executer_requete(sql, (id_note,))
        if not resultat:
            return None
        ligne = resultat[0]
        note = Note(
            valeur=ligne[1],
            id_inscri=ligne[2],
            id_note=ligne[0]
        )
        note.nom_etu = ligne[3]
        note.prenom_etu = ligne[4]
        note.intitule_cours = ligne[5]
        return note

    # Mise à jour d'une note
    def update(self, nouvelle_valeur):
        sql = """
        UPDATE notes SET valeur = %s WHERE id_notes = %s
        """
        executer_requete(sql, (nouvelle_valeur, self.id_note))
        self.valeur = nouvelle_valeur

    # Supprimer une note
    def supprimer(self):
        sql = "DELETE FROM notes WHERE id_notes = %s"
        executer_requete(sql, (self.id_note,))

    def role(self):
        return "note"
