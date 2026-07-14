
article="riz",'haricot','mais','ble','sorgho'
article=input("entrer le nom de l'article:")
if article=='riz':
    prix=6000
elif article=='haricot':
    prix=3000
elif article=='mais':
    prix=1000
elif article=='ble':
    prix=3000
elif article=='sorgho':
    prix=5000
n=int(input("entrer la quantite:"))
total=n*prix
print(f"le total est{total}")
if total>1000:
    total=total*0.1
print(f"le total est{total}")