class Personne():
    def __init__(self,nom,prenom):
        self.nom = nom 
        self.prenom = prenom
        
    def afficher(self):
        print(f"Nom : {self.nom}")   
        print(f"Prenom : {self.prenom}")  
        
    def role(self):
        return "Personne"   