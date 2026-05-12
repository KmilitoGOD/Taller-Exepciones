def convertirNota(nota):
    if nota >= 4.5:
        return "A"
    elif nota >= 4.0:
        return "B"
    elif nota >= 3.0:
        return "C"
    elif nota >= 2.0:
        return "D"
    else:
        return "F"

estudiantesNotas = {
    "Pedro": 4.8,
    "Luisa": 3.7,
    "Andrés": 2.5,
    "Sara": 1.9
}

for estudiante, nota in estudiantesNotas.items():
    print(estudiante, "->", convertirNota(nota))