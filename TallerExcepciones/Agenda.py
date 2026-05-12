agenda_contactos = {}

def agregar_contacto(nombre, telefono):
    agenda_contactos[nombre] = telefono

def buscar_contacto(nombre):
    if nombre in agenda_contactos:
        return agenda_contactos[nombre]
    else:
        return "Contacto no encontrado"

def eliminar_contacto(nombre):
    if nombre in agenda_contactos:
        del agenda_contactos[nombre]
        return "Contacto eliminado"
    else:
        return "El contacto no existe"

agregar_contacto("Carlos", "3001234567")
agregar_contacto("Laura", "3109876543")

print(buscar_contacto("Carlos"))
print(eliminar_contacto("Laura"))
print(agenda_contactos)