package grafo;

public class GrafosLista impleents Grafo{
    private int n;
    private int m;
    private ListaEncadeada[] adj;

    public GrafosLista(int n) {
        this.n = n;
        this.m = 0;
        this.adj = new ListaEncadeada[n];
        for (int i = 0; i < n; i++){
            this.adj[i] = new ListaEncadeada();
        }
    }

    public int ordem() {return n;}

    public int tamanho() {return m; }
    
    public int[] vizinhos(int v){
        return adj[v].paraArray();
    }

    public int grau(int v){
        return adj[v].tamanho;
    }

    public int[] vertices(){
        int[] v = new int[n];
        for(int i = 0 ; i < n; i++) v[i] = i;
        return v;
    }

    public boolean temAresta(int u, int v) {
        return adj[u].contem(v);
    }

    public void inserirAresta(int u, int v) {
        if (u == v) throw new RuntimeException("Lacos nao sao permitidos");
        
        if (!temAresta(u, v)) {
            adj[u].adicionar(v);
            adj[v].adicionar(u);
            m++;
        }
    }
}