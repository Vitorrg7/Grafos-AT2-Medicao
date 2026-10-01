import time
import random
from grafo.lista import GrafoLista
from grafo.matriz import GrafoMatriz
from grafo.triangulos import contar_triangulos

def gerar_grafo_aleatorio(n, densidade, classe_grafo, semente=42):
    random.seed(semente)
    g = classe_grafo(n)
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < densidade:
                g.inserir_aresta(u, v)
    return g

def medir_tempo_mediano(grafo, repeticoes=3):
    tempos = []
    for _ in range(repeticoes):
        inicio = time.perf_counter()
        contar_triangulos(grafo)
        fim = time.perf_counter()
        tempos.append(fim - inicio)
    
    # Extrai a mediana sem importar a biblioteca statistics
    tempos.sort()
    meio = len(tempos) // 2
    if len(tempos) % 2 == 0:
        return (tempos[meio - 1] + tempos[meio]) / 2.0
    return tempos[meio]

def executar_experimento():
    n = 2000
    densidades = [0.001, 0.05, 0.5]
    classes = [("GrafoLista", GrafoLista), ("GrafoMatriz", GrafoMatriz)]
    
    print("| Representação | Densidade (δ) | Vértices (n) | Arestas (m) | Espaço (posições) | Tempo Mediano (s) |")
    print("|---|---|---|---|---|---|")
    
    for densidade in densidades:
        for nome_classe, classe in classes:
            # A mesma semente garante a mesma topologia para ambas as estruturas
            grafo = gerar_grafo_aleatorio(n, densidade, classe, semente=100)
            m = grafo.tamanho()
            
            # Cálculo de espaço matemático (evitando sys.getsizeof)
            if nome_classe == "GrafoLista":
                espaco = n + (2 * m)
            else:
                espaco = n ** 2
                
            tempo_mediano = medir_tempo_mediano(grafo, repeticoes=3)
            
            # Imprime a linha da tabela em formato Markdown
            print(f"| {nome_classe} | {densidade} | {n} | {m} | {espaco} | {tempo_mediano:.4f} |")

if __name__ == "__main__":
    executar_experimento()