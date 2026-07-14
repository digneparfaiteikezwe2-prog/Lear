n=int(input("entrer un nombre:"))
if n<=1:
    print("le nombre n'est pas premier")
else:
    for i in range(2,n):
        if n % i==0:
            print("le nombre n'est pas premier")
            break
    else:
        print("le nombre est premier")