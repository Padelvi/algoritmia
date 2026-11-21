n = int(input())

if n in (9,10):
    print(0)
    exit(0)

leds = (1,2,4,8,16,32,1,2,4,8)
resultados = []
camino = []

def test(h,m) -> bool:
    return h <= 11 and m <= 59

def backtrack(i=0):
    if i==0:
        horas = 0
        minutos = 0
    if i==n:
        resultados.append(camino.copy())
        return

    for decision in (True,False):
        if i < 6:
            minutos_nuevo = minutos + decision*leds[i] # type: ignore
            horas_nuevo = horas # type: ignore
        else:
            minutos_nuevo = minutos # type: ignore
            horas_nuevo = horas + decision*leds[i] # type: ignore

        if not test(horas_nuevo,minutos_nuevo):
            continue

        camino.append(decision)
        horas = horas_nuevo
        minutos = minutos_nuevo
        
        backtrack(i+1)

        camino.pop()
        if i < 6:
            minutos = minutos_nuevo - decision*leds[i]
            # horas = horas_nuevo
        else:
            # minutos = minutos_nuevo
            horas = horas_nuevo - decision*leds[i]

backtrack()

print(len(resultados))
for resultado in resultados:
    h = int(sum(x for x in resultado if type(x) is float))
    m = sum(x for x in resultado if type(x) is int)

    print(f"{h}:{m}" if m>=10 else f"{h}:0{m}")