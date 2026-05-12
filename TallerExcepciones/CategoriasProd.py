productos = [
    ("Laptop", "Tecnología"),
    ("Mouse", "Tecnología"),
    ("Manzana", "Frutas"),
    ("Banano", "Frutas")
]

def agrupar_productos(lista_productos):
    categorias = {}

    for producto, categoria in lista_productos:
        if categoria not in categorias:
            categorias[categoria] = []

        categorias[categoria].append(producto)

    return categorias

print(agrupar_productos(productos))