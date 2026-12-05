from functools import cache

# Reparar los k primeros huesos
@cache
def p(k):
    print("Calculo p para",k)
    if k==0:
        return 0
    # if estados[k-1]:
    #     return p(k-1)
    elif k in (1,2):
        return k
    else:
        print(f"Reparo solo el hueso {k-1} y dejo el resto rotos")
        print(f"Reparo el hueso {k} de un toque")
        print(f"Necesito reparar los {k-2} primeros huesos")
        return q(k-1) + 1 + p(k-2)

# Reparar SOLO el k-ésimo hueso y dejar los demás rotos
@cache
def q(k):
    print("Calculo q para",k)
    if k==0:
        return 0
    # if estados[k-1]:
    #     return 0
    elif k==1:
        return 1
    else:
        print(f"")
        return p(k)+p(k-1)

for _ in range(int(input())):
    n = int(input())
    estados = tuple(map(int,input().split()))

    # pd = dict()
    # pc = dict()

    total = p(n)

    for k in range(n):
        if estados[k]:
            total -= q(k+1)

    p.cache_clear()
    q.cache_clear()

    print(total)