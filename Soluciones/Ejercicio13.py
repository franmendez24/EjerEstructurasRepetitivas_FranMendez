#Fran Mendez Gonzalez 26/11/2026
#Una empresa tiene el registro de las horas que trabaja diariamente un empleado durante
#la semana (seis días) y requiere determinar el total de éstas, así como el sueldo que
#recibirá por las horas trabajadas.

total_horas = 0

precio_hora = float(input("Introduce el precio por hora: "))

for dia in range(1, 7):
    horas = float(input("Introduce las horas trabajadas: "))

    total_horas = total_horas + horas

sueldo = total_horas * precio_hora

print("Total de horas trabajadas:", total_horas)
print("Sueldo semanal:", sueldo, "euros")