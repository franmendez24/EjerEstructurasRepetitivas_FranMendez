#Fran Mendez Gonzalez 26/11/2026
#Escribe un programa que diga si un número introducido por teclado es o no primo. Un
#número primo es aquel que sólo es divisible entre él mismo y la unidad. Nota: Es
#suficiente probar hasta la raíz cuadrada del número para ver si es divisible por algún
#otro número.

numero = int(input("Introduce un número: "))

primo = True

if numero < 2:
    primo = False
else:
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            primo = False

if primo:
    print("El número es primo")
else:
    print("El número no es primo")