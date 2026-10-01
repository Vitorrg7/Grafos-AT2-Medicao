from grafo.leitura import ler_pares, indexar
from grafo.construcao import construir
from grafo.lista import GrafoLista
from grafo.matriz import GrafoMatriz
from grafo.lista import GrafoLista
from grafo.triangulos import contar_triangulos

# Extração e Indexação 

caminho_arquivo = "dados/exemplos.edges"
pares, relatorios = ler_pares(caminho_arquivo)
indice = indexar(pares)

# Injeção e Construção pode se troca 'GrafosLista' por 'GrafosMatriz'

grafos, repetidos = construir(pares, indice, GrafoLista)

# Resultado
print("--- Relatório de Leitura ---")
print(f"Linhas ignoradas: {relatorios['ignoradas']}")
print(f"Laços descartados : {relatorios['lacos']}")
print(f"Aresta repetidas: {repetidos}")

print("\n--- Informações do Grafos ---")
print(f"Vértices (n) : {grafos.ordem()}")
print(f"Arestas (m) : {grafos.tamanho()}")

total_triangulos = contar_triangulos(grafos)
print(f"\n Total de triângulos encontrados: {total_triangulos}")