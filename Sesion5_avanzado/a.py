from heapq import heappush, heappop
from itertools import count

for _ in range(int(input())):
    counter = count()
    heap = []
    tiempos = dict()

    n_correos = int(input())
    ai = list(map(int,input().split()))
    ai.reverse()
    pi = tuple(map(int,input().split()))

    i = 0
    while i < n_correos:
        heappush(heap,(pi[i],next(counter)))
        i+=1