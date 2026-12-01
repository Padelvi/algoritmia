from heapq import heappush, heappop
from itertools import count

inf = float("inf")

# Añadir los correos nuevos
def nuevos_correos(i):
    if i == n_correos:
        return n_correos,inf
    llegada = ai[i]
    while ai[i]==llegada:
        heappush(heap,(pi[i],next(counter)))
        i += 1
        if i == n_correos:
            return n_correos,inf
    siguiente_llegada = ai[i]
    return i,siguiente_llegada

for _ in range(int(input())):
    counter = count(start=1)
    # tiempos = dict()
    heap = []

    n_correos = int(input())
    ai = tuple(map(int,input().split()))
    pi = tuple(map(int,input().split()))

    i,siguiente_llegada = nuevos_correos(0)

    # print(n_correos)
    # print(ai)
    # print(pi)

    t = ai[0]
    seguir = False
    result = []

    while heap or i<n_correos:
        # print(heap)
        if seguir and siguiente_llegada != inf:
            # print(f"El siguiente correo llega en el instante {siguiente_llegada}")
            # print(f"Meto nuevos correos desde el index {i}")
            i,siguiente_llegada = nuevos_correos(i)
            # print(f"Metí correos hasta el index {i} no inclusive")
            # print(heap)
        # else:
        #     print("No metí nuevos correos")

        if not heap:
            # print("Ahora mismo no hay correos")
            # print(f"Espero al instante {siguiente_llegada} para que lleguen nuevos correos")
            t = siguiente_llegada
            seguir = True
            continue

        tiempo_lectura,id = heappop(heap)
        # print(f"El tiempo actual es {t}")
        # print(f"Leo el correo {id} y necesito tiempo {tiempo_lectura}")
        if not result or id != result[-1]:
            result.append(id)
        siguiente_t = t+tiempo_lectura

        if siguiente_t <= siguiente_llegada:
            # print(f"Me da tiempo a leer todo el correo")
            # Este correo se quita, y se saca el siguiente
            t = siguiente_t
            seguir = siguiente_llegada==t
        else:
            # print("Llegan nuevos correos antes,")
            # print(f"solo leo este por {siguiente_llegada-t} instantes")
            seguir = True
            heappush(heap,(tiempo_lectura-(siguiente_llegada-t),id))
            t = siguiente_llegada

    print(*result)
    # print()
    # print("---")
    # print()