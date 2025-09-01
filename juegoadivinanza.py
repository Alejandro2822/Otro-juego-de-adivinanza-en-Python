

import random


numero_secreto = random.randint(1, 100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinar el número secreto!")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input("Adivina un número entre 1 y 99: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Felicidades! ¡Has adivinado el número secreto!")
        adivinado = True
    elif numero > numero_secreto:
        print("El número secreto es menor.")    
    else: 
        print("El número secreto es mayor.")    

    cant_intentos += 1
    print(f"Intentos restantes: {cant_max_intentos - cant_intentos}")

    if cant_intentos == cant_max_intentos and not adivinado:
        print(f"Lo siento, has agotado tus intentos. El número secreto era {numero_secreto}.")
        