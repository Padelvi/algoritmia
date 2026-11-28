"""
Búsqueda tipo DFS
se usa un stack con tuplas de la forma (pos,huevos,diversion,mu), donde:
pos es la posición de la última casa atacada
huevos es el número de huevos ya usados
diversion es la diversion ya acumulada
mu es un bool que representa si la maniobra ya ha sido usada
"""

def proximo_admin(ini):
    nueva_pos = ini+1
    while diversiones[nueva_pos] == 0:
        nueva_pos += 1
        if nueva_pos == n:
            # Se acaba el recorrido
            result[0] = max(result[0],diversion)
            # print(f"Mi nuevo result es {result}")
            return n
    return nueva_pos

for _ in range(int(input())):
    n, k = map(int,input().split())
    diversiones = tuple(map(int,input().split()))
    # print(n,k,diversiones)

    if k == 0:
        print(0)
        continue

    stack = [(pos,1,diversiones[pos],False) for pos in range(n) if diversiones[pos]]
    result = [0]

    while stack:
        # print(stack)
        pos,huevos,diversion,mu = stack.pop()

        # Poner las otras condiciones donde se acaba un recorrido
        if huevos == k or pos == n-1:
            # Resultado nuevo, actualizar
            result[0] = max(result[0],diversion)
            # print(f"Mi nuevo result es {result}")
            continue

        if diversiones[pos+1]:
            # La siguiente casa es de administrador
            if mu:
                # Se acaba el recorrido
                result[0] = max(result[0],diversion)
                # print(f"Mi nuevo result es {result}")
            else:
                # No se puede atacar, hay que usar la maniobra sí o sí
                # Buscamos la próxima casa de admin y la atacamos
                nueva_pos = proximo_admin(pos+1)
                if nueva_pos<n:
                    stack.append(( nueva_pos,huevos+1,diversion+diversiones[nueva_pos],True ))
        else:
            # La siguiente casa NO es de administrador
            # Podemos usar la maniobra o no
            nueva_pos = proximo_admin(pos)

            if nueva_pos == n:
                continue

            stack.append(( nueva_pos,huevos+1,diversion+diversiones[nueva_pos],mu ))

            # Puede ser que podamos usar la maniobra
            # Solamente si la casa en nueva_pos+1 es de admin
            if not mu and nueva_pos+1<n and diversiones[nueva_pos+1]:
                stack.append(( nueva_pos+1,huevos+1,diversion+diversiones[nueva_pos+1],True ))

    print(result[0])