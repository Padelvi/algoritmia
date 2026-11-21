# Al pasar un trozo de la muralla (con tiempo t_trozo) de b a a:
# Ocurre tb -= t_trozo, ta += t_trozo; por tanto, diff = tb-ta -= 2*t_trozo
# Por tanto, hacemos el pase sii abs(diff-2*t_trozo)<tb-ta
# Repetimos esto tantas veces como sea necesario
# El return informa de si hubo que hacer algún cambio
def corregir_tiempo(muralla,distribucion,tiempos,i) -> bool:
    ta,tb = tiempos[i-1],tiempos[i]
    diff = tb-ta
    count = 0
    if diff==0:
        return False
    else:
        while True:
            if diff > 0:
                # Intentamos pasar un elemento b -> a
                t_trozo = muralla[distribucion[i]]
                ta += t_trozo
                tb -= t_trozo
            else:
                # Intentamos pasar un elemento a -> b
                t_trozo = muralla[distribucion[i]-1]
                ta -= t_trozo
                tb += t_trozo

            nueva_diff = tb-ta

            # print(t_trozo)
            # print(diff,nueva_diff)
            
            if abs(nueva_diff) < abs(diff):
                tiempos[i-1],tiempos[i] = ta,tb
                distribucion[i] += 1 if diff > 0 else -1 
                count += 1
                diff = nueva_diff
            else:
                return bool(count)

while True:
    try:
        n,k = map(int,input().split())
        muralla = tuple(map(int,input().split()))
    except EOFError:
        break

    step = n//k

    # print(f"{k} brigadas",muralla)

    # Distribución inicial
    distribucion = list(range(0,k*step,step))
    tiempos = [sum(muralla[ distribucion[i]:distribucion[i+1] ]) for i in range(0,len(distribucion)-1) ]
    tiempos.append(sum(muralla[distribucion[-1]:]))

    # print(distribucion,tiempos)

    cambios = True
    while cambios:
        # Miramos si debemos trasladar algún segmento de muralla a otra brigada
        # Lo repetimos hasta que la muralla se quede igual
        l = [corregir_tiempo(muralla,distribucion,tiempos,i) for i in range(1,k)]
        # print(l)
        cambios = any(l) if l else False

    print(max(tiempos))
    # print("---")