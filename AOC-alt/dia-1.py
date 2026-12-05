from sys import stdin

dinero = 600
count = 0
lista = []

for i,linea in enumerate(stdin.readlines()):
    _,bondad,precio = linea.split(";")
    bondad,precio = int(bondad),int(precio)
    if bondad >= 5:
        lista.append((bondad,-i,precio))
lista.sort(reverse=True)

for _,_,precio in lista:
    dinero -= precio
    count += 1
    if dinero < 0:
        break

print(count)