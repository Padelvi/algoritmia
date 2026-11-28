"""
EQUIVOCADO
Para poder terminar las reparaciones, todos los huesos deben romperse primero.
Después, se reparan 1 a 1, desde el 0 hasta el n-1.
Por tanto, si necesitamos k acciones para romper los n huesos, la respuesta es n+k.
EQUIVOCADO
"""
for _ in range(int(input())):
    n = int(input())
    estados = list(map(int,input().split()))
    print(n,estados)