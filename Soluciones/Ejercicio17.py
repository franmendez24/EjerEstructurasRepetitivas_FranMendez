#Fran Mendez Gonzalez 26/11/2026
#Una empresa les paga a sus empleados con base en las horas trabajadas en la semana.
#Para esto, se registran los días que trabajó y las horas de cada día. Realice un algoritmo
#para determinar el sueldo semanal de N trabajadores y además calcule cuánto pagó la
#empresa por los N empleados.

n = int(input("Introduce el número de trabajadores: "))

total_empresa = 0

for i in range(n):
    print("\nTrabajador", i + 1)

    precio_hora = float(input("Introduce el precio por hora: "))
    dias = int(input("Introduce los días trabajados: "))

    horas_semana = 0

    for d in range(dias):
        horas = float(input("Horas trabajadas el día " + str(d + 1) + ": "))
        horas_semana += horas

    sueldo = horas_semana * precio_hora

    print("Horas trabajadas:", horas_semana)
    print("Sueldo semanal:", sueldo, "€")

    total_empresa += sueldo

print("\nTotal pagado por la empresa:", total_empresa, "€")