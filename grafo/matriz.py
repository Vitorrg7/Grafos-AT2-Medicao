
from grafo.base import Grafo


class GrafoMatriz(Grafo):
    def __init__(self, n):
        self._n = n
        self._m = 0
        self._a = [[0] * n for _ in range(n)]

    def ordem(self):
        return self._n

    def tamanho(self):
        return self._m

    def vizinhos(self, v):
        return (u for u in range(self._n) if self._a[v][u] == 1)

    def tem_aresta(self, u, v):
        return self._a[u][v] == 1

    def inserir_aresta(self, u, v):
        if u == v:
            raise ValueError("laço não é permitido em grafo simples")
        if self._a[u][v] == 1:
            return
        self._a[u][v] = 1
        self._a[v][u] = 1
        self._m += 1