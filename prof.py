from personne import Personne
from bd import executer_requete


class Prof(Personne):
    def __init__(self, nom, prenom,specialite,Email,telephone,id_fac,id_prof= None):
        super().__init__(nom, prenom)

        self.id_prof = id_prof
        self.specialite = specialite
        self.email = Email
        self.telephone = telephone
        self.id_fac = id_fac

    def afficher(self):
        super().afficher()
        print(f"ID: {self.id_prof}")
        print(f"Cours : {self.specialite}")
        print(f"Email : {self.email}")
        print(f"TElephone : {self.telephone}")
        print(f"Faculte : {self.id_fac}")


    def sauvegarder_bd(self):
        requete = """
        INSERT INTO prof ( nom, prenom,specialite,Email,telephone,id_fac)
        VALUES ( %s, %s, %s, %s, %s,%s)
        """
        valeurs = (
           
            self.nom,
            self.prenom,
            self.specialite,
            self.email,
            self.telephone,
            self.id_fac
            
        )
        executer_requete(requete, valeurs)

    @staticmethod
    def lister_bd():
        requete = """
        SELECT  id_prof,nom, prenom,specialite,Email,telephone,id_fac
        FROM prof
        """
        resultats = executer_requete(requete)

        profs = []
        for row in resultats:
            prof = Prof(
                id_prof=row[0],
                nom=row[1],
                prenom=row[2],
                specialite=row[3],                              
                Email= row[4],
                telephone=row[5],
                id_fac=row[6]
            )
            profs.append(prof)

        return profs

    @staticmethod
    def supprimer_bd(id_prof):
        requete = "DELETE FROM prof WHERE id_prof = %s"
        executer_requete(requete, (id_prof,))

    @staticmethod
    def rechercher_par_nom(nom):
        requete = """
        SELECT id_prof, nom, prenom,specialite,Email,telephone,id_fac
        FROM prof
        WHERE nom = %s
        """
        resultats = executer_requete(requete, (nom,))
        
        profs = []
        for ligne in resultats:
            profs.append(
                Prof(
                    id_prof=ligne[0],
                    nom=ligne[1],
                    prenom=ligne[2],
                    specialite=ligne[3],
                    Email=ligne[4],
                    telephone=ligne[5]  ,
                    id_fac=ligne[6]
                )
            )
        return profs
    


    def role(self):
        return "prof"
