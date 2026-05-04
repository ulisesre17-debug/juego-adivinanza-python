

import random


numero_secreto = random.randint(0,100)
cant_intento = 0
cant_inte_max = 5
adivinado = False

print("Bienvenidos al Juego de Adivinar el Numero Secreto, Tienes 5 Intentos")

while not adivinado and cant_intento < cant_inte_max:
    entrada = input("Introduce un numero del 0 al 99: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones has adivinado el numero secreto")
        adivinado = True

    elif numero > numero_secreto:
        print("El numero secreto es menor que el introducido")

    else:
        
        print("El numero secreto es mayor al que introducido")
    cant_intento += 1

if not cant_intento < cant_inte_max:
    print("Game Over! No has adivinado el Numero secreto!")
