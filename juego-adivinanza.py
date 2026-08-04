import random

numero_secreto = random.randint(1, 100)
cant_intentos = 0
cant_max_intentos = 5 
adivinado = False

print("Bienvenido al juego de adivinar el número secreto")

while not adivinado and cant_intentos < cant_max_intentos :

    entrada = input("Introduce un número del 1 al 100: ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Adivinaste el número!")
        adivinado = True

    elif numero < numero_secreto:
        print("El número es mayor al ingresado")

    else:
        print("El número es menor al ingresado")
    cant_intentos +=1
if not cant_intentos < cant_max_intentos :
    print("No has podido adivinar dentro de los 5 intentos")    