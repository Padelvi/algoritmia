from functools import cache
from math import atan2

angulo = lambda p: atan2(p[1],-p[0])
norma = lambda p: p[0]**2 + p[1]**2

# Con esta clave, los resultados ya calculados se guardan
# Dos planetas con el mismo ángulo se ordenan de forma que el más lejano se pone antes
key = cache(lambda p: (angulo(p),-norma(p)))

fail = "0 0"

# Entrada
n_planetas, n_disparos = map(int,input().split())
planetas_xy = []
enemigos = []

for _ in range(n_planetas):
    p = tuple(map(int,input().split()))
    planetas_xy.append(p)
l_pi = list(map(int,input().split())) if n_disparos else []

planetas_xy.sort(key=key)
planetas_polares = [key(planeta) for planeta in planetas_xy]

# Montamos una lista en que cada planeta apunta al siguiente planeta
pointers: list[int] = list(range(n_planetas + 1))
for i in range(n_planetas):
    # Si el planeta no es un enemigo, apuntamos al próximo planeta con el mismo ángulo
    if not planetas_xy[i][2]:
        pointers[i] = i + 1

# Avanzar en la lista de pointers y actualizarla
def avanzar(pos: int) -> int:
    camino = []
    while pos < n_planetas and pointers[pos] != pos:
        camino.append(pos)
        pos = pointers[pos]
    # Actualizar los pointers en los planetas visitados
    for planeta in camino:
        pointers[planeta] = pos
    return pos

def buscar_planeta(pi: int):
    if pi >= n_planetas:
        return None
    pos = avanzar(pi)
    return pos if pos < n_planetas else None

def disparar(pos):
    if pos is None:
        print(fail)
        return

    # Imprimir el mensaje
    planeta = planetas_xy[pos]
    print(planeta[0],planeta[1])

    # Actualizar la lista de pointers
    # Ya lo hace la función avanzar
    pointers[pos] = avanzar(pos + 1)

for pi in l_pi:
    disparar(buscar_planeta(pi))