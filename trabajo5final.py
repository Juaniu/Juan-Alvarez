# Matriz con recursos y horas de trabajo

matriz_horas = [
    ["Juan", 8, 8, 8, 8, 8],
    ["Camilo", 9, 8, 9, 8, 10],
    ["Ana", 7, 8, 8, 7, 8],
    ["Mariana", 10, 10, 9, 10, 8]
]


# Funcion para calcular las horas y clasificar las jornadas

def calcular_jornada(recurso):
    nombre = recurso[0]

    # Sumar horas de lunes a viernes
    total_horas = sum(recurso[1:])

    # Clasificacion segun 40 horas
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estandar"

    return nombre, total_horas, clasificacion


# Recorrer la matriz y mostrar resultados

for recurso in matriz_horas:
    nombre, total, estado = calcular_jornada(recurso)

    print("Recurso:", nombre)
    print("Total horas semanales:", total)
    print("Clasificacion:", estado)
    print("-------------------------------------")