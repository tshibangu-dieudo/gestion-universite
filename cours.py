from bd import executer_requete

class Prof:
    @staticmethod
    def liste_prof():
        sql = "SELECT id_prof, nom, prenom FROM prof"
        result = executer_requete(sql)
        liste = []
        for ligne in result:
            liste.append({"id_prof": ligne[0], "nom": ligne[1], "prenom": ligne[2]})
        return liste

class Classe:
    @staticmethod
    def liste_classe():
        sql = "SELECT id_classe, nom_classe FROM classe"
        result = executer_requete(sql)
        liste = []
        for ligne in result:
            liste.append({"id_classe": ligne[0], "nom_classe": ligne[1]})
        return liste

class Cours:
    def __init__(self, intitule, volumeHoraire, id_prof, id_classe):
        self.intitule = intitule
        self.volumeHoraire = volumeHoraire
        self.id_prof = id_prof
        self.id_classe = id_classe

    def affiche(self):
        print(f"Intitulé : {self.intitule}")
        print(f"Volume horaire : {self.volumeHoraire}")
        print(f"Prof ID : {self.id_prof}")
        print(f"Classe ID : {self.id_classe}")

    def save(self):
        sql = """
        INSERT INTO cours (intitule, Volume_horaire, id_prof, id_classe)
        VALUES (%s, %s, %s, %s)
        """
        valeurs = (self.intitule, self.volumeHoraire, self.id_prof, self.id_classe)
        executer_requete(sql, valeurs)

    @staticmethod
    def liste():
        sql = "SELECT intitule, Volume_horaire, id_prof, id_classe FROM cours"
        result = executer_requete(sql)
        liste = []
        for ligne in result:
            c = Cours(ligne[0], ligne[1], ligne[2], ligne[3])
            liste.append(c)
        return liste
    def role(self):
        return "Cours"

    