"""
Búsqueda tipo DFS en el árbol de decisión
Tuplas del stack en formato (x,long,count), donde:
x es el próximo número a retocar en la muralla
trozo es el trozo de muralla que hay que tratar a continuación
count es el número de cambios que se llevan en dicho camino
"""

inf = float("inf")

for _ in range(int(input())):
    n = int(input())
    muralla = tuple(map(int,input().split()))
    # print(n,muralla)
    stack = [(0,muralla,0)]
    result = inf

    while stack:
        # print(stack)
        x,trozo,count = stack.pop()
        long = len(trozo)

        if count >= result:
            continue

        if long == 1:
            # Resultado nuevo, actualizar
            result = min(result, count + int(trozo[0]!=x))
            # print(f"Mi nuevo result es {result}")
            if result == 0:
                break
            continue

        pos_mitad = long//2
        izq, dcha = trozo[:pos_mitad], trozo[pos_mitad:]
        count_izq, count_dcha = izq.count(x), dcha.count(x)

        stack.append(( x+1,dcha,count+pos_mitad-count_izq ))
        stack.append(( x+1,izq,count+pos_mitad-count_dcha ))

    print(result)