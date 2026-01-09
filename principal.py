
from niveau import classe
def main():
    while True:
        print("1 - enregistre une classe")    
        print("2 - afficher une classe")    
        #print("3 - ajouter une classe")
        print("0 - Quitter")

        choix = input("faite le choix ::")

        if choix =="1":
           
            nom_classe = input("entre la classe :")
            niveau = input("entre le niveau :")
            id_faculte = int(input("entre id de la faculte : "))
            db = classe(nom_classe,niveau,id_faculte)
            db.enregistre()
           
            print("enregistrement avec succes")


        elif choix  =="2":
                      


                fac = classe.affiche()
                if not fac:
                        print("Aucun professeur enregistré.")
                else:
                    for p in fac:
                            print("---------------")
                            print(f"Role : {p.role()}")
                            p.afficher()  
        elif choix =="0":  
              break
main()          

