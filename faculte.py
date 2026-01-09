from bd import executer_requete
class Faculte:
    def __init__(self,nom):
        self.nom = nom

    def afficher(self):
        print(f"FAculte : {self.nom}")    
#pour insert dans le bd 

    def save(self):
        requete  = """
        INSERT INTO FACULTE(nom) values(%s)

        """   
        valeur = (self.nom) 
        executer_requete(requete, valeur)
    @staticmethod
    def lister_bd():
        requete = """
        SELECT  nom
        FROM faculte
        """
        resultats = executer_requete(requete)

        fac = []
        for row in resultats:
            etu = Faculte(
                
                nom=row[0]
                
                
            )
            fac.append(etu)

        return fac

    def role(self):
        return "faculte"     