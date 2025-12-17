print("*** Exerercici: Escriu numeros fins que l'usuari introdueixi 0 ***")

numerosIntroduits = 0

# Demanem un numero que es repiteix mentre el valor no sigui 0
while True:
    try:
        numero = int(input("\nIntrodueix el teu numero: "))
        numerosIntroduits += 1
        print("Has introduit el numero: ", numero)
        if numero == 0:
            print("Has introduit 0, el programa es tancará!")
            print("Els numeros totals que has introduit son: ", numerosIntroduits)
            break
            

    except ValueError:
        print("\nValor incorrecte, has de posar un enter.")