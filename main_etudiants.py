from etudiants import Etudiant
from diba import Date
import re
from bd import executer_requete
def menu_etudiants():
    while True:
         
        
        print("1 - inscrire un Etudiants ")
        print("2 - supprimme unEtudiants ")
        print("3 - affcher le Etudiants  ")
        print("4 - recherche un Etudiants ")
        print("0 - Quitter ")

        choose  = input("faite le choix : ")
        if choose =="1":
            


            nom = input("entre le nom :").upper()
            prenom = input("entre le prenom: ").upper()                     
            
            date = Date()
            Email = input("entre votre Email :")           
            id_classe = int(input("entre le classe :"))
            check = r'^[\w.-]+@[\w.-]+\.\w+$'
            
            if re.match(check,Email):
                bd = Etudiant(nom, prenom,Email,date,id_classe) 
            else:
                    print("Email invalide")   
            
            bd.sauvegarder_bd()
            print("succes")
        elif choose == "2":
            nom = input("Entrez le nom de L'Etudiants : ").upper()
            profs = Etudiant.rechercher_par_nom(nom)

            if not profs:
                print("Aucun etudiants trouvé.")
            else:
                print("\netudiantss trouvés :")
                for p in profs:
                    print("------------------")
                    print(f"ID : {p.id_etu}")
                    p.afficher()

                idetudiants = input("\nEntrez l'ID du professeur à supprimer : ").upper()
                Etudiant.supprimer_bd(idetudiants)
                print("etudiants supprimé avec succès.")

        elif choose =="3":
            profs = Etudiant.lister_bd()
            if not profs:
                print("Aucun etudiants enregistré.")
            else:
                for p in profs:
                    print("---------------")
                    print(f"Role : {p.role()}")
                    p.afficher() 
        elif choose == "4":
            nom = input("Entrez le nom de l'etudiants : ").upper()
            profs = Etudiant.rechercher_par_nom(nom)

            if not profs:
                print("Aucun etudiants trouvé.")
            else:
                print("\nEtudiants trouvés :")
                for p in profs:
                    print("------------------")
                    print(f"ID : {p.id_etu}")
                    p.afficher()                
        elif choose =="0":
            break            