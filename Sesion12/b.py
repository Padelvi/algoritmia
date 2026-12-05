n_personas,n_conexiones = map(int,input().split())
personas: dict[str,int] = dict()
adj: list[set] = []
ini,dest = 0,1

for i in range(n_personas):
    adj.append(set())
    persona = input()
    personas[persona] = i
    if persona == "Pablo":
        ini = i
    elif persona == "Kenny":
        dest = i

for _ in range(n_conexiones):
    p1,p2 = input().split()
    p1,p2 = personas[p1],personas[p2]
    adj[p1].add(p2)
    adj[p2].add(p1)

stack = [ini]
vistos = set()

while stack:
    miembro = stack.pop()

    if miembro in vistos:
        continue
    vistos.add(miembro)

    for amigo in adj[miembro]:
        if amigo == dest:
            print("POSIBLE")
            exit(0)
        stack.append(amigo)

print("IMPOSIBLE")