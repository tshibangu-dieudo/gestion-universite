from personne import Personne
from bd import executer_requete
class Etudiant(Personne):
    def __init__(self, nom, prenom,Email,date_naissance,id_classe,id_etu=None):
        super().__init__(nom, prenom)  
        self.id_etu  = id_etu
        self.email= Email
        self.date = date_naissance
        self.id_classe = id_classe

    def afficher(self):
        super().afficher()   
        print(f"Email  : {self.email}") 
        print(f"Date : {self.date}") 
        print(f" classe : {self.id_classe}")


    def sauvegarder_bd(self):
        requete = """
        INSERT INTO etudiants ( nom, prenom, Email,date_naissance,id_classe)
        VALUES (%s, %s, %s, %s, %s)
        """
        valeurs = (
            
            self.nom,
            self.prenom,
            self.email,
            self.date,           
            self.id_classe

        )
        executer_requete(requete, valeurs)

    @staticmethod
    def lister_bd():
        requete = """
        SELECT  nom, prenom, Email,date_naissance,id_classe
        FROM etudiants
        """
        resultats = executer_requete(requete)

        etud = []
        for row in resultats:
            etu = Etudiant(
                nom=row[0],
                prenom=row[1],
                Email=row[2],
                date_naissance=row[3],                
                id_classe=row[4]
                )

                
            etud.append(etu)

        return etud
    @staticmethod
    def supprimer_bd(id_etu):
        requete = "DELETE FROM etudiants WHERE id_etu= %s"
        executer_requete(requete, (id_etu,))

    @staticmethod
    def rechercher_par_nom(nom):
        requete = """
        SELECT id_etu, nom, prenom,date_naissance,Email,id_classe
        FROM etudiants
        WHERE nom = %s
        """
        resultats = executer_requete(requete, (nom,))
        
        profs = []
        for row in resultats:
            etu = Etudiant(
                id_etu= row[0],
                nom=row[1],
                prenom=row[2],
                Email=row[3],  
                date_naissance= row[4] ,             
                id_classe=row[5]
                )

                
            profs.append(etu)
        return profs    

    def role(self):
        return "etudiant" 
           