from bd import executer_requete

class Niveau:
    def __init__(self, nom_classe, niveau, id_faculte, id_niveau=None):
        self.nom_classe = nom_classe    # Bac 1, Bac 2, ...
        self.niveau = niveau            # 1, 2, 3...
        self.id_faculte = id_faculte    # FK vers faculté
        self.id_niveau = id_niveau      # auto_increment

    def afficher(self):
        print(f"ID Niveau : {self.id_niveau}")
        print(f"Nom Classe : {self.nom_classe}")
        print(f"Niveau : {self.niveau}")
        print(f"Faculté : {self.id_faculte}")

    def enregistre(self):
        """Enregistre le niveau dans la base de données"""
        sql = "INSERT INTO classe (nom_classe, niveau, id_fac) VALUES (%s, %s, %s)"
        valeurs = (self.nom_classe, self.niveau, self.id_faculte)
        executer_requete(sql, valeurs)

    @staticmethod
    def liste():
        """Retourne tous les niveaux disponibles"""
        sql = "SELECT id_classe, nom_classe, niveau, id_fac FROM classe"
        resultats = executer_requete(sql)

        niveaux = []
        for ligne in resultats:
            nv = Niveau(
                nom_classe=ligne[1],
                niveau=ligne[2],
                id_faculte=ligne[3],
                id_niveau=ligne[0]
            )
            niveaux.append(nv)
        return niveaux

    @staticmethod
    def afficher_tous():
        """Affiche tous les niveaux avec faculté"""
        niveaux = Niveau.liste()
        if not niveaux:
            print("Aucun niveau disponible.")
        else:
            print("\n--- Liste des Niveaux ---")
            for n in niveaux:
                print(f"{n.id_niveau} - {n.nom_classe} (Niveau {n.niveau}) - Faculté ID : {n.id_faculte}")

    def role(self):
        return "niveau"
