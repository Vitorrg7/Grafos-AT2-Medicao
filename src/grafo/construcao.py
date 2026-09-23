def construir(pares, indice, classe_fabrica):
#Intancia o grafo passando o N e insere as arestas indexadas

    g = classe_fabrica(len(indice))
    repetidas = 0
    antes = g.tamanho()

    for u, v in pares:
        g.inserir_aresta(indice[u], indice[v])
        if g.tamanho() == antes:
            repetidas += 1
        antes = g.tamanho()
    return g, repetidas