n=int(input("entrer un nombre:"))
if n > 0:
    print("le nombre est positif")
elif n<0:
    print("le nombre est negatif")
else:
    print("le nombre est null")
if n % 2==0:
    print("le nombre est pair")
else :
    print("le nombre est impair")
if n % 3==0:
    print("le nombre est divisible par 3")
elif n % 5==0:
    print("le nombre est divisible par 5")