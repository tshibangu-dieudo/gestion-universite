from datetime import datetime 
def Date():
    while True:
      

        entree = input("entre la date (jj/mm/aaaa) : ")
        jour, mois, annee = entree.split("/")

        date = datetime(int(annee), int(mois), int(jour))

        #print(f"votre date est le : {date.strftime('%Y/%m/%d')}")
        return f"{annee}-{mois}-{jour}"
        
            
                     