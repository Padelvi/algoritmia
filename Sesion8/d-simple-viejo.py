# FUNCIONA
# Pero hace demasiados cálculos innecesarios
def test(distribucion: list[int], pos: int, i: int) -> bool:
    l = len(distribucion)

    if l <= 1:
        return True

    # mat = [ [1 if i==x else 0 for i in range(n)] for x in distribucion] + [[0]*n]*(n-l)
    # Ir cambiando poco a poco en vez de redefinirla siempre en test
    # Pasar directamente mat como argumento
    mat = [ [1 if r==x else 0 for r in range(n)] for x in distribucion]
    print(mat)

    # Solo hay que probar las diagonales que incluyen a la última reina
    # El resto ya se ha probado antes
    d1 = ( mat[i-x][pos+x] for x in range(1,min(1+i,-pos-1)) )
    d2 = ( mat[i-x][pos-x] for x in range(1,min(1+i,pos+1)) )

    # print(tuple(d1),tuple(d2))
    for p in d1:
        if p: return False
    for p in d2:
        if p: return False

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