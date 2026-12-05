# Búsqueda DFS
def explore(ini: int):
    # print(f"Exploro inicialmente el {ini}")
    stack = [ini]

    while stack:
        miembro = stack.pop()

        if miembro in vistos:
            continue
        vistos.add(miembro)

        for amigo in adj[miembro]:
            stack.append(amigo)

for _ in range(int(input())):
    n_miembros, n_amistades = map(int,input().split())

    # Construimos adj
    # adj = {j:[] for j in range(1,n_miembros+1)}
    adj = [set() for _ in range(n_miembros)]
    for _ in range(n_amistades):
        u,v = map(int,input().split())
        # Restamos 1 para tener 0-indexing
        u,v = u-1,v-1
        adj[v].add(u)
        adj[u].add(v)

    # print(n_miembros,n_amistades)
    # print(adj)

    vistos = set()
    result = []

    for i in range(n_miembros):
        if i in vistos:
            # print(f"Me salto {i}")
            continue
        explore(i)
        # Volvemos a 1-indexing
        result.append(i+1)
        # print(f"Ya he visto {vistos}")

    print(len(result))
    print(*result)