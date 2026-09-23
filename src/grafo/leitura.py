def ler_pares(caminho):
    pares = []
    relatorio = {"linhas": 0, "ignoradas": 0, "lacos": 0}
    with open(caminho, 'r',encoding='utf-8') as arquivo:
        for numero, linha in enumerate(arquivo, start=1):
            relatorio["linhas"] += 1
            linha = linha.strip()

            if not linha or linha.startswith("#"):
                relatorio["ignoradas"] += 1
                continue
            
            campos = linha.split()
            u, v = campos[0], campos[1]

            if u == v:
                relatorio["lacos"] += 1
                continue

            pares.append((u,v))

    return pares, relatorio

def indexar(pares):
    indice = {}
    for u, v in pares:

        if u not in indice:
            indice[u] = len(indice)
            
        if v not in indice:
            indice[v] = len(indice)

    return indice