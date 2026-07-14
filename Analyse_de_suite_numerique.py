n=int(input("entrer  un nombre:"))
somme=0
#for i in range(1,n):
#    somme=somme+i
#print(f"la somme est {somme}")
#la somme des nombre pairs
#for i in range(0,n,2):
#    somme=somme+i
#print(f" la somme total des nombres pairs est{somme}")
for i in range(1,n,2):
    somme=somme+i
print(f"la somme total des nombres impairs est {somme}")