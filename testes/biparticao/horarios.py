from grafo.leitura import indexar
from grafo.construcao import construir
from grafo.lista import GrafoLista
from grafo.buscas import biparticao

conflitos = [
    ("Alg.", "Dados"), ("Alg.", "Discreta"), ("Alg.", "Grafos"),
    ("Dados", "Grafos"), ("Dados", "IHC"), ("Discreta", "Grafos"),
    ("Grafos", "Redes"), ("IHC", "Redes")
]

indice = indexar(conflitos)
g, repetidas = construir(conflitos, indice, GrafoLista)

print("--- Teste de Conflito de Horários ---")
resultado = biparticao(g)

if resultado is None:
    print("Resultado: None")
    print("Justificativa: O grafo não é bipartido. Existe um ciclo ímpar de conflitos entre turmas.")
else:
    print(f"Horários distribuídos: {resultado}")