from collections import Counter
from sys import stdin
from heapq import nlargest,nsmallest

l = []
for s in stdin.readlines():
    l.append(int(s))
d = Counter(l)

# Parte 1
# ids = nlargest(3,d.items(),key=lambda tup: tup[1])
# print(ids[0][0]*ids[1][0]*ids[2][0])

ids = nsmallest(3,d.items(),key=lambda tup: tup[1])
print(ids[0][0]*ids[1][0]*ids[2][0])