"""
PRELIMINAR 2: si el k-ésimo hueso empieza en 1 y los demás empiezan en 0
Resolvemos el problema en los k-1 primeros huesos (recursión) para ponerlos todos a 0
Continuamos el problema: p(n)-p(k)
"""

from functools import cache

# Con todos inicialmente 0
@cache
def p(n):
    if n in (0,1,2):
        return n
    else:
        return 1 + p(n-1) + 2*p(n-2)

@cache
def solve(estado):
    n = len(estado)
    if n==0:
        return 0
    elif n==1:
        return 0 if estado[0] else 1
    else:
        k = n-1
        while not estado[k]:
            k -= 1
            if k==-1:
                return p(n)
        print(k,estado)
        return solve(estado[:k])+p(n)-p(k)

for _ in range(int(input())):
    input()
    estado_ini = tuple(map(int,input().split()))

    print(solve(estado_ini))

    p.cache_clear()
    solve.cache_clear()