from prof import Prof
import re
from bd import executer_requete


def valider_email(email):
    pattern = r'^[\w.-]+@[\w.-]+\.\w+$'
    return re.match(pattern, email) is not None


def valider_telephone(telephone):
    pattern = r'^(\+?\d{1,3})?\d{9,12}$'
    return re.match(pattern, telephone) is not None

def menu_prof():
    while True:
         
        
        print("1 - inscrire un professeur ")
        print("2 - supprimme un proffesseur ")
        print("3 - affcher le prof  ")
        print("4 - recherche un prof ")
        print("0 - Quitter ")

        choose  = input("faite le choix : ")
        if choose =="1":
            


            nom = input("entre le nom :").upper()
            prenom = input("entre le prenom: ").upper()
            specialite = input("entre votre specialite :")
            email = input("entre votre Email :")
            telephone = input("entre votre numero de telephone : ")
            id_fac = int(input("entre le faculte :"))

            if not valider_email(email):
                print("Email invalide")
                return   # ou continue

            if not valider_telephone(telephone):
                print("Numéro de téléphone invalide")
                return   # ou continue

            # ✅ TOUT est valide → création UNE SEULE FOIS
            bd = Prof(nom, prenom, specialite, email, telephone, id_fac)
            bd.sauvegarder_bd()
            print("Succès 👍")

        elif choose == "2":
            nom = input("Entrez le nom du professeur : ").upper()
            profs = Prof.rechercher_par_nom(nom)

            if not profs:
                print("Aucun professeur trouvé.")
            else:
                print("\nProfesseurs trouvés :")
                for p in profs:
                    print("------------------")
                    print(f"ID : {p.id_prof}")
                    p.afficher()

                idprof = input("\nEntrez l'ID du professeur à supprimer : ").upper()
                Prof.supprimer_bd(idprof)
                print("Professeur supprimé avec succès.")

        elif choose =="3":
            profs = Prof.lister_bd()
            if not profs:
                print("Aucun professeur enregistré.")
            else:
                for p in profs:
                    print("---------------")
                    print(f"Role : {p.role()}")
                    p.afficher() 
        elif choose == "4":
            nom = input("Entrez le nom du professeur : ").upper()
            profs = Prof.rechercher_par_nom(nom)

            if not profs:
                print("Aucun professeur trouvé.")
            else:
                print("\nProfesseurs trouvés :")
                for p in profs:
                    print("------------------")
                    print(f"ID : {p.id_prof}")
                    p.afficher()      
        elif choose =="0":
            break                      