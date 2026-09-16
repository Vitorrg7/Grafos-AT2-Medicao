package grafo;

public class ListaEncadeada {
    NO inicio;
    int tamanho = 0;

    public boolean contem(int valor) {
        NO  atual = inicio;
        while (atual != null) {
            if (atual.valor == valor) return true;
            
            atual = atual.prox;
            
        }
        return false;
    }

    public void adicionar(int valor){
        if(!contem(valor)){
            NO novo = new NO(valor);
            novo.prox = inicio;
            inicio = novo;
            tamanho++.
        }
    }

    public int[] paraArray() {
        int[] arr = new int[tamanho];
        NO atual = inicio;
        for (int i = 0; i < tamanho ; i++){
            arr[i] = atual.valor;
            atual = atual.prox;
        }
        return arr;
    }
}