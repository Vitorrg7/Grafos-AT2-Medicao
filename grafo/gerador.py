import random
from grafo.lista import GrafoLista
from grafo.matriz import GrafoMatriz

def gerar_grafo_aleatorio(n, densidade, classe_grafo, semente=42):
    """
    Gera um grafo aleatório percorrendo todos os pares u < v.
    A semente é fixada para garantir reprodutibilidade.
    """
    random.seed(semente)
    g = classe_grafo(n)
    
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < densidade:
                g.inserir_aresta(u, v)
                
    return g

if __name__ == "__main__":
    n = 2000
    densidades = [0.001, 0.05, 0.5]
    
    # O limite máximo de arestas num grafo simples não direcionado
    max_arestas = (n * (n - 1)) / 2

    for d in densidades:
        print(f"--- Gerando grafo com densidade-alvo {d} ---")
        
        # Pode injetar GrafoMatriz aqui para testar a outra representação
        grafo = gerar_grafo_aleatorio(n, d, GrafoLista, semente=100)
        
        m_real = grafo.tamanho()
        densidade_real = m_real / max_arestas
        
        print(f"Vértices (n): {grafo.ordem()}")
        print(f"Arestas (m): {m_real}")
        print(f"Densidade medida: {densidade_real:.4f}\n")