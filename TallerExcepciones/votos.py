def contar_votos(lista_votos, candidatos_validos):
    resultados = {}
    votos_invalidos = 0

    for candidato in candidatos_validos:
        resultados[candidato] = 0

    for voto in lista_votos:
        if voto in candidatos_validos:
            resultados[voto] += 1
        else:
            votos_invalidos += 1

    total_validos = sum(resultados.values())

    ganador = max(resultados, key=resultados.get)
    porcentaje = (resultados[ganador] / total_validos) * 100

    print("Resultados:", resultados)
    print("Votos inválidos:", votos_invalidos)
    print("Ganador:", ganador)
    print("Porcentaje:", round(porcentaje, 2), "%")

candidatos = ["Ana", "Luis", "Carlos"]

votos = ["Ana", "Luis", "Ana", "Carlos", "Pedro", "Ana", "Luis"]

contar_votos(votos, candidatos)