from collections import deque

inf = float("inf")

def add(x,c):
    if x not in visitados and 0<=x<=m:
        q.append((x,c))

for _ in range(int(input())):
    m,a,b,k = map(int,input().split())
    if k:
        prohibidos = set(map(int,input().split()))
    else:
        prohibidos = set()

    if a==b:
        print(0)
        continue

    if b < a:
        if prohibidos & set(range(b+1,a)):
            print("IMPOSIBLE")
        else:
            print(a-b)
        continue

    # Si no tenemos ningún caso especial, hacemos una búsqueda tipo BFS
    q = deque([(a,0)])
    visitados = prohibidos.copy()
    result = inf

    while q:
        # print(q)
        # print(visitados)
        num,count = q.popleft()
        # if num in visitados or num<0 or num>m:
        #     continue

        if num == b:
            result = min(result,count)
        elif b < num:
            visitados.add(num)
            add(num-1,count+1)
        else:
            visitados.add(num)
            add(2*num,count+1)
            add(num+1,count+1)
            add(num-1,count+1)

    if result==inf:
        print("IMPOSIBLE")
    else:
        print(result)