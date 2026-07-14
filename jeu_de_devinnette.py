nombre_secret=19
essaie=5
while essaie>0:
    n=int(input("entrer un nombre secret:"))
    essaie-=1
    print(f"le nombre d'essaie qui reste est{essaie}")
    if n<19:
        print("le nombre choisit est plus petit que le nombre secret")
    elif n==19:
        print("le nombre choisit est egale au nombre secret")
        break
    else:
        print("le nombre est plus grand que le nombre secret")
