def calcular_promedio(lista_notas):
    return sum(lista_notas) / len(lista_notas)

def nota_mayor(lista_notas):
    return max(lista_notas)

def nota_menor(lista_notas):
    return min(lista_notas)

notas_estudiante = [3.5, 4.2, 2.8, 5.0, 4.1]

print("Promedio:", calcular_promedio(notas_estudiante))
print("Nota más alta:", nota_mayor(notas_estudiante))
print("Nota más baja:", nota_menor(notas_estudiante))