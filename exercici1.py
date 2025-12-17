print("*** Exercici: Programa que demani 1 numero i mostri els numeros fins al numero demanat utilitzant while***")


# Demanem un valor que no pot ser negatiu ni diferent a un enter.
cadenaDeNumeros = 0
while True:
    try:
        numero = int(input("\nIntrodueix el teu numero: "))
        if numero > 0:
            break
        else:
            print("No pots posar negatius.")

    except ValueError:
        print("\nValor incorrecte, has de posar un enter.")
    
# Bucle que es repeteix mentre la cadenaDeNumeros no sigui igual al numero escollit
while True:

    cadenaDeNumeros += 1
    print(cadenaDeNumeros)

    if cadenaDeNumeros == numero:
        print("\nNumero escollit alcanzat, el teu numero es: ", numero)
        break