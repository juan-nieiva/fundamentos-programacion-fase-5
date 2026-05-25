# Matriz vacía
recursos = []

# Registrar 4 empleados
for i in range(4):

    print("\nRegistro del recurso", i + 1)

    nombre = input("Ingrese el nombre: ")

    lunes = int(input("Horas del lunes: "))
    martes = int(input("Horas del martes: "))
    miercoles = int(input("Horas del miércoles: "))
    jueves = int(input("Horas del jueves: "))
    viernes = int(input("Horas del viernes: "))

    # Guardar datos en lista
    recurso = [nombre, lunes, martes, miercoles, jueves, viernes]

    # Agregar a la matriz
    recursos.append(recurso)


# Función
def calcular_jornada(horas):

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Mostrar resultados
print("\nRESULTADOS FINALES")

for recurso in recursos:

    nombre = recurso[0]

    horas = recurso[1:]

    total, clasificacion = calcular_jornada(horas)

    print("\nNombre:", nombre)
    print("Total horas:", total)
    print("Clasificación:", clasificacion)