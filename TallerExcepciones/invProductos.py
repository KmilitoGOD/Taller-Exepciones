inventario_productos = [
    {"nombre": "Mouse", "precio": 50000, "cantidad": 3},
    {"nombre": "Teclado", "precio": 80000, "cantidad": 2},
    {"nombre": "Monitor", "precio": 700000, "cantidad": 1}
]

def calcular_total_inventario(lista_productos):
    total = 0

    for producto in lista_productos:
        total += producto["precio"] * producto["cantidad"]

    return total

print("Valor total del inventario:", calcular_total_inventario(inventario_productos))