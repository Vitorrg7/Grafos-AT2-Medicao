package grafo;

public interface Grafo{
    int ordem();
    int tamanho();
    int[] vizinhos(int v);
    boolean temAresta(int u, int v);
    void inserirAresta(int u, intv);
    int grau(int v);
    int[] vertices();
}