temperaturas_ciudades = {
    "Bogotá": [18, 19, 17, 16, 20],
    "Medellín": [28, 30, 27, 29, 31],
    "Cali": [32, 33, 31, 34, 35]
}

def temperaturaMayor(datos):
    ciudad_caliente = ""
    temp_max = -999

    for ciudad, temperaturas in datos.items():
        if max(temperaturas) > temp_max:
            temp_max = max(temperaturas)
            ciudad_caliente = ciudad

    return ciudad_caliente, temp_max

def temperaturaMenor(datos):
    ciudad_fria = ""
    temp_min = 999

    for ciudad, temperaturas in datos.items():
        if min(temperaturas) < temp_min:
            temp_min = min(temperaturas)
            ciudad_fria = ciudad

    return ciudad_fria, temp_min

print("Ciudad más caliente:", temperaturaMayor(temperaturas_ciudades))
print("Ciudad más fría:", temperaturaMenor(temperaturas_ciudades))