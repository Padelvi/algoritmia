"""
PRELIMINAR: si todos los huesos empiezan en 0
REPARACIÓN DEL INICIO HACIA EL FINAL
Sabemos que p_1=1,p_2=2
Fórmula recursiva: supongo que necesito p_k pasos para reparar (o romper) LOS k PRIMEROS huesos, y conozco los p_n desde 1 hasta n-1
Para n huesos, tengo que:
Reparar los n-1 primeros huesos: p_(n-1)
Romper los n-2 primeros huesos: p_(n-2)
Reparar el n-ésimo hueso: 1
Reparar los n-2 primeros huesos: p_(n-2)
Luego, tenemos que p_n = 1 + p_(n-1) + 2*p_(n-2)
"""

from functools import cache

@cache
def calc(n):
    if n==1:
        return 1
    elif n==2:
        return 2
    else:
        return 1 + calc(n-1) + 2*calc(n-2)

for _ in range(int(input())):
    n = int(input())
    print(calc(n))