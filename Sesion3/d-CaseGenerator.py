from random import randint
n = randint(9000,10000)
m = randint(9000,10000)
puntos = list()
for _ in range(n):
    x = randint(-10**6,10**6)
    y = randint(1,10**6)
    r = randint(0,1)
    if (x,y,0) in puntos or (x,y,1) in puntos:
        n -= 1
        continue
    puntos.append((x,y,r))

print(n,m)
for tup in puntos:
    print(*tup)

l = [randint(1,n) for _ in range(m)]
print(*l)