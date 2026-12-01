from functools import cache

inf = float("inf")
# keys = dict()
# def get_key(horas):
#     if horas in keys:
#         return keys[horas]
#     else:
#         key = cache(lambda tup: tup[0]-horas*tup[1])
#         keys[horas] = key
#         return key

# Añadir los djs nuevos
def nuevos_djs(i):
    if i == n_djs:
        return n_djs,inf
    tup4 = info[i]
    t_llegada = tup4[0]
    while info[i][0]==t_llegada:
        s.add(info[i][1:])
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

    # Ordenar por tiempos de llegada
    info = sorted(zip(tiempos,aceptaciones,repets),key=lambda tup: tup[0])
    s = set()

    i,siguiente_llegada = nuevos_djs(0)
    # print(i,siguiente_llegada)

    t = 0
    seguir = False
    result = 0
    actual = None
    actual_usado = False

    while t < n_horas_total:
        print(f"Info: t={t}, siguiente llegada en {siguiente_llegada}")
        print(s)
        if seguir and siguiente_llegada != inf:
            # print(f"El siguiente dj llega en el instante {siguiente_llegada}")
            # print(f"Meto nuevos djs desde el index {i}")
            i,siguiente_llegada = nuevos_djs(i)
            # print(f"Metí djs hasta el index {i} no inclusive")
            # print(heap)
        else:
            print("No metí nuevos djs")

        # Primera vez
        if actual is None:
            n_horas = n_horas_total if siguiente_llegada==inf else siguiente_llegada-t
            actual = max(s,key=get_key(n_horas))
            s.remove(actual)
        else:
            # Comparo el actual con los nuevos
            # CONSEGUIMOS EL MEJOR DJ del set
            n_horas = n_horas_total-t if siguiente_llegada==inf else siguiente_llegada-t
            print(f"Voy a avanzar {n_horas} horas, desde {t} hasta {siguiente_llegada}")
            key = get_key(n_horas)
            nuevo = max(s,key=key)
            if key(nuevo) > -n_horas*actual[1] if actual_usado else key(actual):
                actual = nuevo
                actual_usado = False
                s.remove(actual)
            else:
                # Nos quedamos con el actual
                pass

        if not s:
            n_horas = n_horas_total-t
            result += (not actual_usado)*actual[0]-n_horas*actual[1]
            break

        ### PROCESAMOS LA SUMA DE ACEPTACIÓN
        print(f"El tiempo actual es {t}")
        print(f"El dj actual tiene {actual[0],actual[1]}")
        if not actual_usado:
            n_horas = 1

        result += (not actual_usado)*actual[0]-n_horas*actual[1]
        t += n_horas
        seguir = siguiente_llegada==t
        actual_usado = True
        print(f"Llevo {result} de aceptación hasta el tiempo {t} inclusive")
        ###

    print(result)