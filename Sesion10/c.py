from heapq import heappush

n = int(input())
personas = list(map(int,input().split()))
heap = []
result = []

for _ in range(n):
    heappush(heap,personas.pop())
    result.append(heap[0])

print(*result[::-1])