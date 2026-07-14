n=int(input("entrer un nombre:"))
somme=0
for i in range(1,11):
    print(f"{n*i}")
    somme=somme+(n*i)
    produit=n*10
print(f"la somme total est {somme}")

print(f"le grand produit est {produit}")