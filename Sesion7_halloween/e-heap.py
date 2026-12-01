from heapq import heappop, heappush

"""
Algoritmo voraz: en cada hora, seleccionamos el DJ que nos aporta más a la aceptación total. Usamos un heap.
Tuplas del heap: se insertan y se extraen en la forma (ai,bi)
Dentro del heap se ordenan por ai-bi, la aceptación ganada tocando una noche
"""

inf = float("inf")
process_in = lambda tup: (tup[1]-tup[0],tup[1])
process_out = lambda tup: (-tup[0]+tup[1],tup[1])

class Heap:
    def __init__(self):
        self.heap = list()

    def push(self,item):
        heappush(self.heap,process_in(item))

    def pop(self) -> tuple[int,int]:
        return process_out(heappop(self.heap))

    def __getitem__(self, key):
        return process_out(self.heap.__getitem__(key))

    def __len__(self):
        return len(self.heap)

    def __str__(self) -> str:
        return str(self.heap)

# Añadir los djs nuevos
def nuevos_djs(i):
    if i == n_djs:
        return n_djs,inf
    tup4 = info[i]
    t_llegada = tup4[0]
    while info[i][0]==t_llegada:
        # print(info[i][1:])
        heap.push(info[i][1:])
        i += 1
        if i == n_djs:
            return n_djs,inf
    siguiente_llegada = info[i][0]
    return i,siguiente_llegada

for _ in range(int(input())):
    n_horas_total, n_djs = map(int,input().split())
    aceptaciones = tuple(map(int,input().split()))
    repets = tuple(map(int,input().split()))
    tiempos = tuple(map(int,input().split()))

    heap = Heap()
    info = sorted(zip(tiempos,aceptaciones,repets),key=lambda tup: tup[0])

    i,siguiente_llegada = nuevos_djs(0)
    # print(i,siguiente_llegada)

    t = 0
    seguir = False
    result = 0
    actual = None
    actual_usado = False

    while t < n_horas_total:
        # print(f"Info: t={t}, siguiente llegada en {siguiente_llegada}")
        # print(heap)
        if seguir and siguiente_llegada != inf:
            # print(f"El siguiente dj llega en el instante {siguiente_llegada}")
            # print(f"Meto nuevos djs desde el index {i}")
            i,siguiente_llegada = nuevos_djs(i)
            # print(f"Metí djs hasta el index {i} no inclusive")
            # print(heap)
        # else:
        #     print("No metí nuevos djs")

        ### COMPARAMOS EL DJ ACTUAL CON EL MEJOR DEL HEAP
        if actual is None:
            # print("Actualizamos el dj actual")
            actual = heap.pop()
        # print(f"El tiempo actual es {t}")
        # print(f"El dj actual tiene {actual[0],actual[1]}")

        if heap:
            if actual_usado:
                # Miramos en el heap por si hay que actualizar
                nuevo = heap[0]
                # print(f"El tiempo actual es {t}")
                # print(f"El dj nuevo tiene {nuevo[0],nuevo[1]}")

                # El DJ actual ya sumó su ai a la cuenta
                # Si se queda una noche más, solo sumamos su -bi
                if nuevo[0]-nuevo[1] > -actual[1]:
                    # Cambiamos el DJ y quitamos el nuevo del heap
                    actual = nuevo
                    heap.pop()
                    actual_usado = False
        ###

        ### PROCESAMOS LA SUMA DE ACEPTACIÓN
        if not actual_usado:
            result += actual[0]-actual[1]
            n_horas = 1
        else:
            n_horas = n_horas_total if siguiente_llegada==inf else siguiente_llegada-t
            # print(f"Solo uso este por {n_horas} instantes, mientras no lleguen otros")

            result -= n_horas*actual[1]

        t += n_horas
        seguir = siguiente_llegada==t
        actual_usado = True
        # print(f"Llevo {result} de aceptación hasta el tiempo {t} inclusive")
        ###

    print(result)
"""
"""