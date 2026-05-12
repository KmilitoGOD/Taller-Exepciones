def estudiantesAprobados(lista_estudiantes):
    aprobados = []

    for nombre, nota in lista_estudiantes:
        if nota >= 3.0:
            aprobados.append((nombre, nota))

    return aprobados

datos_estudiantes = [
    ("Juan", 4.0),
    ("Ana", 2.5),
    ("Luis", 3.8),
    ("Camila", 2.9)
]

print("Aprobados:", estudiantesAprobados(datos_estudiantes))