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

    for pos in set(range(n))-set(distribucion):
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

    distribucion: list[int] = []
    resultados = []

    backtrack()

    print(len(resultados))