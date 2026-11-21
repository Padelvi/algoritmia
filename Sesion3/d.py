from functools import cache
from bisect import bisect_left as bisect
from math import atan2

angulo = lambda p: atan2(p[1],-p[0])
norma = lambda p: p[0]**2 + p[1]**2

@cache
def key(p: tuple):
    return (angulo(p),-norma(p))

def buscar_planeta(angulo,pi):
    i = bisect(planetas,(angulo,0),lo=1+pi,key=key)
    while planetas[i][2]==0:
        i += 1
    return i

def disparar(pos):
    planetas[pos][2] = 0

n_planetas, n_disparos = map(int,input().split())
planetas = []
for _ in range(n_planetas):
    p = list(map(int,input().split()))
    planetas.append(p)
l_pi = list(map(int,input().split()))
    
for _ in range(n_disparos):
    disparar(buscar_planeta())