from grafo.lista import GrafoLista
from grafo.matriz import GrafoMatriz
from grafo.buscas import (
    bfs, caminho_bfs, dfs, componentes,
    encontrar_ciclo, biparticao,
)

arestas = [(0, 1), (0, 2), (1, 3), (2, 3),
           (2, 4), (3, 5), (4, 5), (5, 6)]

for classe in (GrafoLista, GrafoMatriz):
    g = classe(8)
    for u, v in arestas:
        g.inserir_aresta(u, v)
    distancia, pai = bfs(g, 0)
    print(classe.__name__)
    print("Distâncias:", distancia)
    print("Caminho até 6:", caminho_bfs(distancia, pai, 6))
    print("Componentes:", componentes(g))
    print("Ciclo:", encontrar_ciclo(g))
    print("Cores:", biparticao(g))