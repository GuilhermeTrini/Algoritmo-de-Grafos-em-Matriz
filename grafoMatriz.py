def Inicializar(numVertices):
    if numVertices < 0:
        print("Numero de vertices invalido")
        exit(1)

    grafo = {
    "numVertices" : numVertices ,
    "matriz" : [] 
    }
    
    for i in range(numVertices):
        grafo["matriz"].append([])
        for j in range(numVertices):
            grafo["matriz"][i].append(0)

    return grafo

def Adicionar(grafo, v1, v2):
    if v1 >= grafo["numVertices"] or v2 >= grafo["numVertices"]:
        print("Vertice(s) invalido(s)")
        exit(1)
    
    grafo["matriz"][v1][v2] += 1
    grafo["matriz"][v2][v1] += 1

def Remover(grafo, v1, v2):
    if v1 >= grafo["numVertices"] or v2 >= grafo["numVertices"]:
        print("Vertice(s) invalido(s)")
        exit(1)
    if temAresta(grafo, v1, v2):
        grafo["matriz"][v1][v2] -= 1
        grafo["matriz"][v2][v1] -= 1

def Exibir(grafo):
    print("      ", end = "")

    for i in range(grafo["numVertices"]):
        print(f"  {i}  |", end = "")
    print("")

    for i in range(grafo["numVertices"]):
        print(f"  {i}  |", end = "")

        for j in range(grafo["numVertices"]):
            print(f"  {grafo['matriz'][i][j]}  |", end = "")

        print("")

def temAresta(grafo, v1, v2):
    if v1 >= grafo["numVertices"] or v2 >= grafo["numVertices"]:
        print("Vertice(s) invalido(s)")
        exit(1)
    if grafo["matriz"][v1][v2] >= 1:
        return True
    return False

def grauVertice(grafo, v):
    if v >= grafo["numVertices"]:
        print("Vertice invalido")
        exit(1)

    cont = 0
    for i in range(grafo["numVertices"]):
        cont += grafo["matriz"][v][i]
    return cont
