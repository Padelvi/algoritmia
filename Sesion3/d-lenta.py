from functools import cache
from bisect import bisect_left as bisect
from math import atan2

angulo = lambda p: atan2(p[1],-p[0])
norma = lambda p: p[0]**2 + p[1]**2
key = cache(lambda p: (angulo(p),-norma(p)))
fail = "0 0"

def buscar_planeta(pi):
    if pi >= n_planetas:
        return None
    pos = pi
    while not enemigos[pos]:
        # print(f"No puedo disparar a pos {pos}")
        pos += 1
        if pos >= n_planetas:
            return None
        tup = (planetas_polares[pos-1][0],0)
        pos = bisect(planetas_polares,tup,lo=pos,hi=n_planetas)
        # print(pos)
    return pos

def disparar(pos):
    if pos is None:
        print(fail)
    else:
        enemigos[pos] = False
        planeta = planetas_xy[pos]
        print(planeta[0],planeta[1])

n_planetas, n_disparos = map(int,input().split())
planetas_xy = []

for _ in range(n_planetas):
    p = tuple(map(int,input().split()))
    planetas_xy.append(p)
l_pi = list(map(int,input().split())) if n_disparos else []

planetas_xy.sort(key=key)
planetas_polares = [key(planeta) for planeta in planetas_xy]

# Lista de planetas que pueden ser disparados
# Luego se puede ir modificando
enemigos = [bool(p[2]) for p in planetas_xy]

# print(planetas_xy)
# print(planetas_polares)
# print(enemigos)

for pi in l_pi:
    disparar(buscar_planeta(pi))