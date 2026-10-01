# Item 3 — Matriz de incidência de $G-ce$

Para obter o grafo $G-ce$, foi removida a aresta $ce$ do grafo original. Assim, o conjunto de vértices permanece

$$
V = \{a,b,c,d,e,f\},
$$

enquanto o conjunto de arestas passa a ser

$$
E = \{ab,ac,bd,bc,cd,de,ef\}.
$$

A matriz de incidência possui os vértices nas linhas e as arestas nas colunas. Um valor igual a $1$ indica que o vértice é incidente à aresta, enquanto $0$ indica que não há incidência.

## Matriz de incidência de $G-ce$

|        Vértice       |    ab |    ac |    bd |    bc |    cd |    de |    ef |  Grau |
| :------------------: | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: |
|         **a**        |     1 |     1 |     0 |     0 |     0 |     0 |     0 | **2** |
|         **b**        |     1 |     0 |     1 |     1 |     0 |     0 |     0 | **3** |
|         **c**        |     0 |     1 |     0 |     1 |     1 |     0 |     0 | **3** |
|         **d**        |     0 |     0 |     1 |     0 |     1 |     1 |     0 | **3** |
|         **e**        |     0 |     0 |     0 |     0 |     0 |     1 |     1 | **2** |
|         **f**        |     0 |     0 |     0 |     0 |     0 |     0 |     1 | **1** |
| **Soma das colunas** | **2** | **2** | **2** | **2** | **2** | **2** | **2** |     — |

Todas as colunas da matriz possuem soma igual a **2**, pois cada aresta possui exatamente dois vértices incidentes.

Além disso, a soma de cada linha corresponde ao grau do respectivo vértice no grafo $G-ce$. Assim, a sequência dos graus é:

$$
(2,3,3,3,2,1).
$$

## Alterações em relação ao grafo $G$

A aresta removida foi:

$$
ce
$$

Portanto, somente os vértices $c$ e $e$ têm seus graus alterados.

* Vértice $c$: grau passou de $4$ para $3$.
* Vértice $e$: grau passou de $3$ para $2$.

As demais linhas permanecem inalteradas.

Assim, a remoção da aresta $ce$ provoca alterações somente nas linhas correspondentes aos vértices **$c$** e **$e$**.
