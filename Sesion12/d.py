# Búsqueda DFS
def explore(ini: tuple[int,int]) -> int:
    # print(f"Exploro inicialmente el {ini}")
    stack = [ini]
    count = 0

    while stack:
        p = stack.pop()
        # print(f"Veo el punto {p} y llevo {count} corrillos")

        if p not in pendientes:
            # print(f"{p} no está en pendientes: sigo")
            continue
        count += 1
        pendientes.remove(p)

        x,y = p
        if x > 0:
            stack.append((x-1,y))
            # print(f"Añado el punto {(x-1,y)}")
        if x < nfil-1:
            stack.append((x+1,y))
            # print(f"Añado el punto {(x+1,y)}")
        if y > 0:
            stack.append((x,y-1))
            # print(f"Añado el punto {(x,y-1)}")
        if y < ncol-1:
            stack.append((x,y+1))
            # print(f"Añado el punto {(x,y+1)}")

    return count


for _ in range(int(input())):
    nfil,ncol = map(int,input().split())
    t_max = 0
    corrillos = 0

    pendientes = set()

    for f in range(nfil):
        s = input()
        for c in range(ncol):
            if s[c]=="#":
                pendientes.add((f,c))

    # print(pendientes)

    while pendientes:
        casilla = pendientes.pop()
        pendientes.add(casilla)
        t = explore(casilla)
        corrillos += 1
        if t > t_max:
            t_max = t

    print(corrillos,t_max)