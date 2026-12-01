#Fran Mendez Gonzalez 26/11/2026
#Escribir un programa que imprima todos los números pares entre dos números que se le
#pidan al usuario.

num1 = int(input("Introduce el primer número: "))
num2 = int(input("Introduce el segundo número: "))

for i in range(num1, num2 + 1):
    if i % 2 == 0:
        print(i)