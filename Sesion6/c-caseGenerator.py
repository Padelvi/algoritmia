from random import randint

print(20)
n = 20000
k = 90
for _ in range(20):
    print(n,k)
    ai = [randint(-50,100) for _ in range(n)]
    print(*ai)