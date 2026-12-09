#Fran Mendez Gonzalez 26/11/2026
#Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta que
#seleccionamos la opción de “Salir”.

opcion = 0

while opcion != 4:
    print("\n--- MENU ---")
    print("1. Saludar")
    print("2. Mostrar un mensaje")
    print("3. Mostrar un número")
    print("4. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        print("Hola, bienvenido")

    elif opcion == 2:
        print("Este es un programa de ejemplo")

    elif opcion == 3:
        print("El número es 10")

    elif opcion == 4:
        print("Saliendo del programa...")

    else:
        print("Opción incorrecta")
