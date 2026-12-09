#Fran Mendez Gonzalez 26/11/2026
#Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta que
#Mostrar en pantalla los N primero número primos. Se pide por teclado la cantidad de
#números primos que queremos mostrar.

n = int(input("¿Cuántos números primos quieres mostrar? "))

numero = 2
contador = 0

while contador < n:
    es_primo = True

    for i in range(2, numero):
        if numero % i == 0:
            es_primo = False
            break

    if es_primo:
        print(numero)
        contador += 1

    numero += 1