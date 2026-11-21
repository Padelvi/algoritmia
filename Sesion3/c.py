from itertools import accumulate

while True:
    try:
        n,k = map(int,input().split())
        muralla = tuple(map(int,input().split()))
    except EOFError:
        break

    # Intervalo de la solución: el máximo de la lista y la suma de la lista
    mi = max(muralla)
    ma = sum(muralla)

    if k==1:
        print(ma)
        continue

    # Hacemos búsquedas binarias en acc
    while mi < ma:
        posible_tiempo = (mi+ma)//2

        # print(f"Probamos {posible_tiempo}, usando mi={mi} y ma={ma}")

        acc = 0
        brigadas = 1

        for h in muralla:
            if acc+h > posible_tiempo:
                brigadas += 1
                acc = h
            else:
                acc += h

            if brigadas > k:
                break
        
        if brigadas <= k:
            # posible_tiempo es mayor o igual que la solución
            ma = posible_tiempo
        else:
            # posible_tiempo es menor (estricto) que la solución
            mi = posible_tiempo+1


    # print()
    print(ma)