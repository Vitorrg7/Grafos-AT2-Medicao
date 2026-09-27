from .leitura import ler_pares, indexar
from .construcao import construir
from .lista import GrafoLista
from .matriz import GrafoMatriz
from .triangulos import contar_triangulos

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