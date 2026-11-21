def es_siempre_x(muralla: list, x: int) -> bool:
    for elem in muralla:
        if elem != x:
            return False
    return True

def es_buena(muralla: list, n: int, x: int = 0) -> bool:
    if n == 1:
        if muralla[0] == x:
            return True
        else:
            return False
    else:
        pos_mitad = n//2
        izq, dcha = muralla[:pos_mitad], muralla[pos_mitad:]
        if es_siempre_x(izq,x):
            return es_buena(dcha,pos_mitad,x+1)
        elif es_siempre_x(dcha,x):
            return es_buena(izq,pos_mitad,x+1)
        else:
            return False
        
def retocar(muralla: list, n: int, x: int= 0, acc: int = 0):
    # print(f"Acc: {acc}")
    if n == 1:
        if muralla[0] == x:
            return acc
        else:
            return 1+acc
    else:
        pos_mitad = n//2
        izq, dcha = muralla[:pos_mitad], muralla[pos_mitad:]
        count_izq, count_dcha = izq.count(x), dcha.count(x)
        if count_dcha > count_izq:
            return retocar(izq,pos_mitad,x+1,acc+pos_mitad-count_dcha)
        elif count_izq > count_dcha:
            return retocar(dcha,pos_mitad,x+1,acc+pos_mitad-count_izq)
        else:
            return min(retocar(izq,pos_mitad,x+1,acc+pos_mitad-count_dcha), retocar(dcha,pos_mitad,x+1,acc+pos_mitad-count_izq))

for _ in range(int(input())):
    n = int(input())
    muralla = list(map(int,input().split()))
    # print(n,muralla)
    # print(es_buena(muralla,n))
    print(retocar(muralla,n,0))
