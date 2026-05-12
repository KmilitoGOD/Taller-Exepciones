def contar_palabras(lista_palabras):
    frecuencias = {}

    for palabra in lista_palabras:
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1

    return frecuencias

palabras = ["sol", "luna", "sol", "estrella", "luna", "sol"]

print(contar_palabras(palabras))