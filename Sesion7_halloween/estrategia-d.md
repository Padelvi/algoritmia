Supongamos que tenemos un inicio fijo, estamos situados en la última casa atacada l, hemos gastado h huevos (de los k totales)
Observamos las siguientes casas de administradores disponibles hacia la derecha: l+1,l+2.   
Lista exhaustiva de decisiones factibles que pueden formar parte de un camino válido y óptimo desde ese punto:

### Estado A: Maniobra ya gastada
El avance en este estado está completamente determinado a priori. Hay dos opciones:
- Avanzar normalmente:
    - Condición de validez: Aún nos quedan huevos (h<K), existe la siguiente casa de administrador, y esta no es l+1. Es óptima siempre que es válida.
- Detenerse (Fin del recorrido): Siempre es válido detenerse, pero solo será óptimo en este estado cuando no podamos atacar​.

### Estado B: Aún NO hemos hecho la maniobra
En este estado, el avance no está determinado a priori: hay que probar distintas decisiones.
- Avanzar normalmente:
    - Condición de validez: Aún nos quedan huevos (h<K), existe la siguiente casa de administrador, y esta no es l+1. Es óptima siempre que es válida.
        - Cuando la maniobra sigue disponible, no sabemos a priori si esta opción es la óptima.
            - Para determinarlo: Terminamos el camino y guardamos la diversión obtenida en cada rama.
    - Saltar la próxima de administrador​ usando la maniobra y atacar l+2:
        - Condiciones de validez:
            - Nos quedan huevos (h<K) y existe la casa que vamos a atacar.
            - La casa omitida es adyacente a la casa que acabamos de atacar o a la que vamos a atacar tras el salto.
            - La casa tras el salto (ci+2ci+2​) no es adyacente a nuestra casa actual (pi+2>pi+1pi+2​>pi​+1, lo cual se cumple siempre al haber una casa intermedia).   
        - Por qué puede ser óptima:
            - Caso obligatorio: Si pi+1=pi+1pi+1​=pi​+1, es la única forma de no quedarnos bloqueados y seguir sumando casas.   
            - Caso voluntario: Si pi+1>pi+1pi+1​>pi​+1 pero pi+2=pi+1+1pi+2​=pi+1​+1, nos permite sacrificar una casa ci+1ci+1​ de bajo valor para alcanzar ci+2ci+2​ (o desbloquear una secuencia muy valiosa tras ci+2ci+2​). En este caso, terminamos el camino y guardamos la diversión obtenida en cada rama.
    - Detenerse (Fin del recorrido):
        Condición de validez: Siempre es válido, pero solo puede ser óptimo cuando es imposible ejecutar otra opción.

Resumen estructural para programar esto

Para cada posición inicial posible (todas las casas de administradores), realizamos el recorrido y guardamos todos los resultados.

Si te fijas, desde cualquier estado (i,h,maniobra_usada)(i,h,maniobra_usada):

    Si maniobra_usada == True, no hay bifurcación (como máximo 1 transición válida: ir a i+1i+1 si pi+1>pi+1pi+1​>pi​+1, o parar).   

    Si maniobra_usada == False, hay como máximo 2 transiciones (ir a i+1i+1 sin maniobra, o saltar a i+2i+2 gastando la maniobra).   