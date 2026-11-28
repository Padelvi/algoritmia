def pprint(franjas: set):
    if not franjas:
        print("NINGUNO")
        return

    l = sorted(franjas)
    for i in range(len(franjas)):
        if i==len(franjas)-1:
            print(*l[i])
            return
        print(*l[i],end=" ")

for _ in range(int(input())):
    n = int(input())

    # Recogemos aparte a la primera persona
    alguien = {tuple(map(int,input().split())) for _ in range(int(input()))}
    todos = alguien.copy()

    for _ in range(n-1): # n: cada iteración es una persona
        nuevas_franjas = set()

        for _ in range(int(input())): # k: cada iteración es una franja
            franja = tuple(map(int,input().split()))
            alguien.add(franja)
            nuevas_franjas.add(franja)

        todos.intersection_update(nuevas_franjas)

    pprint(todos)
    pprint(alguien)