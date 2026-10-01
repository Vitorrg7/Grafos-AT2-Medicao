
from grafo.base import Grafo


class GrafoLista(Grafo):
    def __init__(self, n):
        self._n = n
        self._m = 0
        self._adj = [set() for _ in range(n)]

    def ordem(self):
        return self._n

    def tamanho(self):
        return self._m

    def vizinhos(self, v):
        return iter(self._adj[v])

    def grau(self, v):
        return len(self._adj[v])

    def tem_aresta(self, u, v):
        return v in self._adj[u]

    def inserir_aresta(self, u, v):
        if u == v:
            raise ValueError("laço não é permitido em grafo simples")
        if v not in self._adj[u]:
            self._adj[u].add(v)
            self._adj[v].add(u)
            self._m += 1