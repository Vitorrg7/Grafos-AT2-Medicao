def bfs(g, origem):
    n = g.ordem()
    if not 0 <= origem < n:
        raise ValueError("origem fora do grafo")
        
    distancia = [None] * n
    pai = [None] * n
    distancia[origem] = 0
    
    # Lista nativa + ponteiro no lugar do deque
    fila = [origem]
    inicio = 0 

    while inicio < len(fila):
        u = fila[inicio]
        inicio += 1
        
        for v in g.vizinhos(u):
            if distancia[v] is None:
                distancia[v] = distancia[u] + 1
                pai[v] = u
                fila.append(v)

    return distancia, pai


def caminho_bfs(distancia, pai, destino):
    if not 0 <= destino < len(pai):
        raise ValueError("destino fora do grafo")
    if distancia[destino] is None:
        return None
        
    caminho = []
    v = destino
    while v is not None:
        caminho.append(v)
        v = pai[v]
        
    caminho.reverse()
    return caminho


def dfs(g):
    n = g.ordem()
    entrada = [0] * n
    saida = [0] * n
    pai = [None] * n
    raiz = [None] * n
    tempo = 0

    for r in g.vertices():
        if entrada[r] != 0:
            continue
            
        tempo += 1
        entrada[r] = tempo
        raiz[r] = r
        pilha = [(r, iter(g.vizinhos(r)))]

        while pilha:
            u, vizinhos = pilha[-1]
            try:
                v = next(vizinhos)
            except StopIteration:
                tempo += 1
                saida[u] = tempo
                pilha.pop()
                continue

            if entrada[v] == 0:
                pai[v] = u
                raiz[v] = r
                tempo += 1
                entrada[v] = tempo
                pilha.append((v, iter(g.vizinhos(v))))

        return pai, entrada, saida, raiz


def encontrar_ciclo(g):
    pai, entrada, saida, raiz = dfs(g)
    
    for u in g.vertices():
        for v in g.vizinhos(u):
            if u >= v:
                continue
            if pai[u] == v or pai[v] == u:
                continue
                
            a, b = (u, v) if entrada[u] < entrada[v] else (v, u)
            ciclo = [b]
            while ciclo[-1] != a:
                ciclo.append(pai[ciclo[-1]])
            ciclo.append(b)
            return ciclo
            
    return None


def componentes(g):
    pai, entrada, saida, raiz = dfs(g)
    grupos = {}
    
    for v in g.vertices():
        grupos.setdefault(raiz[v], []).append(v)
        
    return list(grupos.values())


def biparticao(g):
    cor = [None] * g.ordem()
    
    for r in g.vertices():
        if cor[r] is not None:
            continue
            
        cor[r] = 0
        
        # Lista nativa + ponteiro no lugar do deque
        fila = [r]
        inicio = 0
        
        while inicio < len(fila):
            u = fila[inicio]
            inicio += 1
            
            for v in g.vizinhos(u):
                if cor[v] is None:
                    cor[v] = 1 - cor[u]
                    fila.append(v)
                elif cor[v] == cor[u]:
                    return None
                    
    return cor