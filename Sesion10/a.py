for _ in range(int(input())):
    n,q = map(int,input().split())
    d = dict()
    for _ in range(n):
        nombre, lugar = input().split()
        if lugar in d:
            d[lugar].add(nombre)
        else:
            d[lugar] = {nombre}

    for lugar in d:
        d[lugar] = sorted(d[lugar])

    for _ in range(q):
        l = d.get(input(),None)
        if l:
            print(*l)
        else:
            print("NINGUNO")

    print("---")