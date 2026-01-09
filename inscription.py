from bd import executer_requete

# =====================
# Classe légère pour l'affichage dans l'inscription
# =====================
class Etudiant:
    def __init__(self, id_etu, nom, prenom):
        self.id_etu = id_etu
        self.nom = nom
        self.prenom = prenom

class Cours:
    def __init__(self, id_cours, intitule):
        self.id_cours = id_cours
        self.intitule = intitule

# =====================
# Classe Inscription
# =====================
class Inscription:
    def __init__(self, id_etu, id_cours, semestre, annee, id_inscri=None):
        self.id_etu = id_etu
        self.id_cours = id_cours
        self.semestre = semestre
        self.annee = annee
        self.id_inscri = id_inscri

    def enregistrer(self):
        sql = """
        INSERT INTO inscription (id_etu, id_cours, semestre, anne)
        VALUES (%s, %s, %s, %s)
        """
        valeurs = (self.id_etu, self.id_cours, self.semestre, self.annee)
        executer_requete(sql, valeurs)

    @staticmethod
    def lister():
        """Retourne toutes les inscriptions avec infos étudiant et cours"""
        sql = """
        SELECT i.id_inscri, e.nom, e.prenom, c.intitule, i.semestre, i.anne
        FROM inscription i
        JOIN etudiants e ON i.id_etu = e.id_etu
        JOIN cours c ON i.id_cours = c.id_cours
        """
        resultats = executer_requete(sql)
        liste = []
        for ligne in resultats:
            ins = Inscription(
                id_etu=None,       # On n'a plus besoin de l'id ici
                id_cours=None,
                semestre=ligne[4],
                annee=ligne[5],
                id_inscri=ligne[0]
            )
            # Stocker les noms pour l'affichage
            ins.nom_etu = ligne[1]
            ins.prenom_etu = ligne[2]
            ins.intitule_cours = ligne[3]
            liste.append(ins)
        return liste

    def afficher(self):
        print(f"ID Inscription : {self.id_inscri}")
        print(f"Étudiant : {self.nom_etu} {self.prenom_etu}")
        print(f"Cours : {self.intitule_cours}")
        print(f"Semestre : {self.semestre}")
        print(f"Année : {self.annee}")

    def role(self):
        return "inscription"

    @staticmethod
    def afficheEtudiants():
        sql = "SELECT id_etu, nom, prenom FROM etudiants"
        resultats = executer_requete(sql)
        liste = [Etudiant(row[0], row[1], row[2]) for row in resultats]
        return liste

    @staticmethod
    def afficherCours():
        sql = "SELECT id_cours, intitule FROM cours"
        resultats = executer_requete(sql)
        liste = [Cours(row[0], row[1]) for row in resultats]
        return liste
