import random

print("Hello, World!")
print("this is cabezon")
print()
print("¡Juego de adivinar el número!")
print("Estoy pensando en un número del 1 al 100.")

secreto = random.randint(1, 100)
intentos = 0

while True:
    entrada = input("Tu intento: ").strip()
    if not entrada.isdigit():
        print("Escribe un número entero, por favor.")
        continue

    intento = int(entrada)
    if not 1 <= intento <= 100:
        print("El número debe estar entre 1 y 100.")
        continue

    intentos += 1
    if intento < secreto:
        print("Más alto ⬆️")
    elif intento > secreto:
        print("Más bajo ⬇️")
    else:
        print(f"¡Correcto! Era {secreto}. Lo lograste en {intentos} intentos. 🎉")
        break
