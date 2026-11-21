def test(distribucion: list[int], pos: int, i: int) -> bool:
    if not distribucion:
        return True

    for f,c in enumerate(distribucion):
        if f+c==i+pos or f-c==i-pos:
            return False
    return True

def backtrack(i=0):
    # Caso base: guardar distribuciones correctas
    if i == n:
        resultados.append(tuple(distribucion))
        return

    if i in precolocadas.keys():
        # print(f"Fila determinada: reina en {precolocadas[i]}")
        probar = (precolocadas[i],)
    else:
        probar = range(n)

    for pos in probar:
        # Filas y columnas distintas
        if pos in distribucion:
            continue

        # Casillas rotas
        if (i,pos) in rotas:
            continue

        # Descartamos casos
        if not test(distribucion,pos,i):
            continue

        # Paso 1: avanzamos
        distribucion.append(pos)

        # Paso 2: nos adentramos en esta rama
        backtrack(i+1)

        # Paso 3: retrocedemos
        distribucion.pop()

for _ in range(int(input())):
    n = int(input())

    precolocadas = dict()
    rotas = []
    terminar = False
    for f in range(n):
        linea = input()
        # print(linea)
        for c,char in enumerate(linea):
            if char=="#": rotas.append((f,c))
            if char=="R":
                if f in precolocadas:
                    terminar = True
                precolocadas[f] = c

    if terminar:
        print(0)
        continue

    # print(precolocadas,rotas)
    
    distribucion: list[int] = []
    resultados = []

    backtrack()

    print(len(resultados))