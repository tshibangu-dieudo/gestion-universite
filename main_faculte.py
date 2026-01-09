from faculte import Faculte
def menu_faculte():
    while True :
        print("1 - ajouter une faculte ")
        print("2 - afficher toute le faculte")
        
        print("0 - Quitter")

        choix = input("faite le choix :")

        if choix =="1":
            nom = input("entre le nom de la faculte")
            bd = Faculte(nom)
            bd.save()
        elif choix =="2":
            fac = Faculte.lister_bd()
            if not fac:
                print("aucune faculte") 
            else:
                print("voici la liste de faculte ")
                for p in fac :
                    print("-------------")
                    print(f" Role : {p.role()}")    
                    p.afficher() 
        elif choix =="0":
            break              