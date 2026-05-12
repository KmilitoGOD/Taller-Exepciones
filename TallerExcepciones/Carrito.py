carrito = []

def agregar_producto(nombre, precio):
    carrito.append({"nombre": nombre, "precio": precio})

def aplicar_descuento(total, descuento):
    return total - (total * descuento / 100)

def calcular_total():
    total = 0

    for producto in carrito:
        total += producto["precio"]

    return total

agregar_producto("Celular", 1200000)
agregar_producto("Audífonos", 150000)

total_compra = calcular_total()
total_descuento = aplicar_descuento(total_compra, 10)

print("Total sin descuento:", total_compra)
print("Total con descuento:", total_descuento)