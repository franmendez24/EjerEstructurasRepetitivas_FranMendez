#Fran Mendez Gonzalez 26/11/2026
#Escribe un programa que pida el límite inferior y superior de un intervalo. Si el límite
#inferior es mayor que el superior lo tiene que volver a pedir. A continuación, se van
#introduciendo números hasta que introduzcamos el 0. Cuando termine el programa dará
#las siguientes informaciones:
# La suma de los números que están dentro del intervalo (intervalo abierto).
# Cuantos números están fuera del intervalo.
# He informa si hemos introducido algún número igual a los límites del intervalo.

inferior = int(input("Introduce el límite inferior: "))
superior = int(input("Introduce el límite superior: "))

while inferior > superior:
    print("El límite inferior no puede ser mayor que el superior")
    inferior = int(input("Introduce el límite inferior: "))
    superior = int(input("Introduce el límite superior: "))

suma = 0
fuera = 0
iguales = False

numero = int(input("Introduce un número (0 para terminar): "))

while numero != 0:

    if numero > inferior and numero < superior:
        suma = suma + numero

    elif numero < inferior or numero > superior:
        fuera = fuera + 1

    else:
        iguales = True

    numero = int(input("Introduce otro número (0 para terminar): "))

print("Suma de los números dentro del intervalo:", suma)
print("Cantidad de números fuera del intervalo:", fuera)

if iguales:
    print("Se ha introducido algún número igual a los límites")
else:
    print("No se ha introducido ningún número igual a los límites")