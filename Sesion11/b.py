from heapq import heappop,heappush,heappushpop

n,k = map(int,input().split())
heap = []
for _ in range(n):
    evento,x = map(int,input().split())

    if evento==1:
        if len(heap) == k:
            heappushpop(heap,x)
        else:
            heappush(heap,x)
    else:
        heappush(heap,x+heappop(heap))

print(sum(heap))