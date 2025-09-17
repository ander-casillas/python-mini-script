#!/usr/bin/env python3
import random

def juego_adivina():
    print("Adivina el número entre 1 y 100")

    numero_secreto = random.randint(1, 100)
    intentos = 0
    adivinado = False

    while not adivinado:
        try:
            intento = int(input("Tu número: "))
            intentos += 1

            if intento < numero_secreto:
                print("Demasiado bajo")
            elif intento > numero_secreto:
                print("Demasiado alto")
            else:
                print(f"¡Correcto! El número era {numero_secreto}")
                print(f"Tardaste {intentos} intentos adivinarlo")
                adivinado = True
        except ValueError:
            print("Introduce un número válido")

if __name__ == "__main__":
    juego_adivina()

