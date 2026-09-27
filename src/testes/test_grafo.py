from grafo.lista import GrafoLista
from grafo.matriz import GrafoMatriz


arestas = [
    (0, 1),  # ab
    (0, 2),  # ac
    (1, 2),  # bc
    (1, 3),  # bd
    (2, 3),  # cd
    (2, 4),  # ce
    (3, 4),  # de
    (4, 5),  # ef
]


def testar(GrafoClasse):
    grafo = GrafoClasse(6)

    for u, v in arestas:
        grafo.inserir_aresta(u, v)

    print(f"\nTestando {GrafoClasse.__name__}")

    # Ordem
    print("n =", grafo.ordem())
    assert grafo.ordem() == 6

    # Tamanho
    print("m =", grafo.tamanho())
    assert grafo.tamanho() == 8

    # Graus
    graus = [grafo.grau(v) for v in grafo.vertices()]
    print("Graus =", graus)

    assert sorted(graus, reverse=True) == [4, 3, 3, 3, 2, 1]

    # Soma dos graus
    soma_graus = sum(graus)
    print("Soma dos graus =", soma_graus)
    print("2m =", 2 * grafo.tamanho())

    assert soma_graus == 2 * grafo.tamanho()

    print("Teste OK!")


testar(GrafoLista)
testar(GrafoMatriz)