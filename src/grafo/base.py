
# --> Comparar matriz de adjacência, lista de adjacência e matriz de incidência.

# --> Escolher a representação a partir da densidade do grafo e das operações previstas.
# --> Estimar o custo em tempo e em espaço de cada operação em cada representação.
# --> Implementar um tipo abstrato de grafo sobre as estruturas de Estrutura de Dados.
# --> Ler um grafo a partir de um arquivo e conferir se o que foi lido é o que o arquivo descreve.



class Grafo:
    """Grafo simples não orientado com vértices 0, 1, ..., n-1."""

    def ordem(self):
        raise NotImplementedError

    def tamanho(self):
        raise NotImplementedError

    def vizinhos(self, v):
        raise NotImplementedError

    def tem_aresta(self, u, v ):
        raise NotImplementedError

    def inserir_aresta(self, u, v):
        raise NotImplementedError

    def vertices(self):
        return range(self.ordem())

    def grau(self, v):
        return sum(1 for _ in self.vizinhos(v))