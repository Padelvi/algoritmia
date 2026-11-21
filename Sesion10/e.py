n = int(input())
# print("lala",n)

if n in (9,10):
    print(0)
    exit(0)

leds = (1,2,4,8,16,32,1,2,4,8)
resultados = []
camino = []

def test(i,count) -> bool:
    # Aquí, i es la longitud de la lista
    # print(f"Test {camino}, i={i}")
    if count > i:
        return False
    if i <= 6:
        # Comprobamos minutos
        return sum(x for x,decision in zip(leds,camino) if decision) <= 59
    else:
        # Comprobamos horas
        return sum(x for x,decision in zip(leds[6:],camino[6:]) if decision) <= 11

def backtrack(i=0,count=0):
    # Aquí, i es la longitud de la lista cuando se empieza a ejecutar esta instancia de backtrack
    if i==10:
        if count == n:
            m = sum(x*decision for x,decision in zip(leds[:6],camino[:6]))
            h = sum(x*decision for x,decision in zip(leds[6:],camino[6:]))
            if m <=59 and h <= 11:
                resultados.append((h,m))
        return

    posibles = (True,False)
    for decision in posibles:
        if not test(i,count):
            continue

        camino.append(decision)
        # print(camino)
        backtrack(i+1,count+decision)
        camino.pop()

backtrack()

print(len(resultados))
for h,m in sorted(resultados):
    print(f"{h}:{m}" if m>=10 else f"{h}:0{m}")