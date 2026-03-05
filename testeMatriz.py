import grafoMatriz

grafo = grafoMatriz.Inicializar(5)

grafoMatriz.Adicionar(grafo, 2, 3)
grafoMatriz.Adicionar(grafo, 4, 1)
grafoMatriz.Adicionar(grafo, 3, 2)
grafoMatriz.Adicionar(grafo, 2, 1)
grafoMatriz.Adicionar(grafo, 3, 0)

grafoMatriz.Exibir(grafo)
print("Tem aresta entre os vertices 4 e 1: ", grafoMatriz.temAresta(grafo, 4, 1))
print("Tem aresta entre os vertices 4 e 0: ", grafoMatriz.temAresta(grafo, 4, 0))

for i in range(5):
    print(f"Grau do vertice {i}: {grafoMatriz.grauVertice(grafo, i)}")

grafoMatriz.Remover(grafo, 4, 2)
grafoMatriz.Exibir(grafo)
