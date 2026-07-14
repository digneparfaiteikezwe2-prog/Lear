mot_de_passe="python2026"
i=3
#code=input("entrer le code pin:")
while i>0:
    code=input("entrer le code pin:")
    i=i-1
    print(f"il nous reste que {i}essaies")
    if code=='python2026':
        print("le code est correct")
        break
    else:
        print('mot de passe incorrect')

