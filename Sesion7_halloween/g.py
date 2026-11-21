# Por si hay un ciclo negativo
def dfs(adj: dict,orig,dest):
    vistos = set()
    camino = [orig]

    while camino:
        nodo = camino.pop()

        if nodo in vistos:
            continue

        vistos.add(nodo)
        for siguiente in adj[nodo]:
            if siguiente in (2*dest,2*dest+1):
                return True
            camino.append(siguiente)

    return False

def bellman_ford(nodos, num_nodos, aristas, ini):
    # Por si acaso
    adj_calculado = False
    
    # Distancias iniciales
    dist = {v: float("inf") for v in nodos}
    dist[ini] = 0
    # Relajar num_vertices-1 veces
    for _ in range(num_nodos-1):
        for u, v, w in aristas:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    # Un pase más: si hay mejorías, hay un ciclo negativo
    for u, v, w in aristas:
        if dist[u] + w < dist[v]:
            if not adj_calculado:
                adj = calcular_adj(aristas)
                adj_calculado = True
            if dfs(adj,v,dest): # type: ignore
                print("AYUDA")
                exit(0)
    else:
        return dist

def calcular_adj(aristas) -> dict:
    adj = dict()

    for u,v,_ in aristas:
        if u in adj:
            adj[u].append(v)
        else:
            adj[u] = [v]

    return adj


# Entrada
num_nodos, num_aristas = map(int,input().split())
nodos_ml = set()
for _ in range(num_nodos):
    nodo,tipo = input().split()
    if tipo=="L":
        nodos_ml.add(int(nodo))

# Construir las aristas del grado modificado
# El nodo k se convierte en los nodos (k,0)==2k y (k,1)==2k+1
aristas = []
for _ in range(num_aristas):
    u,v,w = map(int,input().split())
    if v in nodos_ml:
        # Nodo ml
        aristas.append((2*u,2*v+1,w))
        aristas.append((2*u+1,2*v,-w))
    else:
        # Nodo normal
        aristas.append((2*u,2*v,w))
        aristas.append((2*u+1,2*v+1,-w))

ini, dest = map(int,input().split())

# Para probar que la entrada esté bien
# print(nodos_ml)
# print(aristas)
# print(ini,dest)

# Inicio en el grafo modificado
ini_prob = 2*ini
if ini in nodos_ml:
    ini_prob += 1

distancias = bellman_ford(range(2*num_nodos),2*num_nodos,aristas,ini_prob)
# print(distancias)
dist = min(distancias[2*dest],distancias[2*dest+1])
print("AYUDA" if dist==float("inf") else dist)