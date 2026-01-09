

while True:
        try:
            n = int(input("entre un nombre:"))
        
            if 0<= n<=20:
                print(n)
            else:
                pass
                #print("n invalide")  
        except ValueError:
            pass          
            print(f"{T} {n} ")    
        T = input("entre votre nom :") 