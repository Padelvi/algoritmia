n_personas,n_conexiones = map(int,input().split())
personas: dict[str,int] = dict()
adj: list[set] = []

for i in range(n_personas):
    adj.append(set())
    persona = input()
    personas[persona] = i

for _ in range(n_conexiones):
    p1,p2 = input().split()
    p1,p2 = personas[p1],personas[p2]
    adj[p1].add(p2)
    adj[p2].add(p1)