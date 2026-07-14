while True:
 print("==MENU==")
 print("1.addition")
 print("2.parite")
 print("3.table de multiplication")
 print("4.quitter")
 choix=input("entrer le choix:")
 if not choix in ["1",'2','3','4']: 
    print("choix invalide")
 elif choix=='4': 
    print("merci de nous faire confiance")
    break
 elif choix=='1': 
    a=int(input("entrer le premier nombre: "))
    b=int(input("entrer le second nombre:"))
    print(f"l'addition de a et b est {a+b}")
 elif choix=='2':
    n=int(input("entre un nombre:"))
    if n % 2==0:
        print("le nombre est pair")
    else:
        print("le nombre est impair")
 elif choix=='3':
     n=int(input("entrer un nombre:"))
     for i in range(1,13):
         print(f"{n}*{i}={n*i}")
