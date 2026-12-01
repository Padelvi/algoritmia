from random import randint

print(5)

for _ in range(5):
    n = randint(30,50)
    m = randint(30,50)

    ai = [randint(0,1000) for _ in range(m)]
    bi = [randint(0,1000) for _ in range(m)]
    ti = [0]+[randint(0,n) for _ in range(m-1)]

    print(n,m)
    print(*ai)
    print(*bi)
    print(*ti)