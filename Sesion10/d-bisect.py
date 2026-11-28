from bisect import bisect_left,bisect_right
from functools import cache

# key = cache(lambda x: (len(x),x))

key = lambda x: cache( lambda s: (max(len(s),x),s) )
key_inf = cache( lambda s: (len(s),s) )

n = int(input())
words = []
for _ in range(n):
    words.append(input())
words.sort()
print(words)

m = int(input())
for _ in range(m):
    busqueda = input()
    k = key_inf(busqueda)
    print(busqueda)
    l = len(busqueda)
    i = bisect_left(words,k,key=key(l))
    j = bisect_right(words,k,key=key(l))
    print(i,words[i])
    print(j,words[j])
    print()