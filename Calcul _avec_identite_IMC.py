annee_actuel=2026
nom=input("entrer le nom de l'utilisateur:")
age=int(input("entrer l'age de l'utilisateur:"))
taille=float(input("entrer la taille de l'utilisateur:"))
poids=float(input("entrer le poids de l'utilisateur:"))
annee_de_naissance=annee_actuel-age
print(f"tu es ne en {annee_de_naissance}")
IMC=poids/(taille*taille)
if IMC<18.5:
    print("insuffisance")
elif IMC>18.5 and IMC<=24.9:
    print("surpoids")
elif IMC>25 and IMC<=29.9:
    print("surpoids")
elif IMC>=30:
    print("obesite")