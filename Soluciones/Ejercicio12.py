#Fran Mendez Gonzalez 26/11/2026
#Realizar un algoritmo para determinar cuánto ahorrará una persona en un año, si al final
#de cada mes deposita cantidades variables de dinero; además, se quiere saber cuánto
#lleva ahorrado cada mes.

ahorro = 0

for mes in range(1, 13):
    cantidad = float(input("¿Cuánto dinero has ahorrado este mes? "))

    ahorro = ahorro + cantidad

    print("Ahorro acumulado:", ahorro)

print("Total ahorrado en el año:", ahorro, "euros")