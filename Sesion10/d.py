from collections import deque

d = {chr(97+i):i for i in range(26)}
trie: list = 26*[None]
trie.append(False)

def insert(word: str):
    node = trie
    for char in word:
        if node[d[char]] is None:
            # print(f"Sustituyo una lista nueva en {d[char]}, con letra {char}")
            node[d[char]] = 26*[None]
            node[d[char]].append(False)
        # else:
            # print(f"Letra {char} ya puesta")
        node = node[d[char]]
    node[-1] = True

def walk(s: str) -> list|None:
    node = trie
    for char in s:
        node = node[d[char]]
        
        if node is None:
            return None

        # print(f"Encontré la letra {char}")

    return node

# Exploración de la rama correcta del Trie usando BFS
def explore(ini: list) -> str:
    if ini[-1]:
        return ""
    
    q = deque([("",ini)])
    while q:
        # print(q)
        s,node = q.popleft()

        terminar = True
        for char in d.keys():
            nd = node[d[char]]
            if nd is None:
                continue
            if nd[-1]:
                return s+char
            terminar = False
            q.append((s+char,nd))

        if terminar:
            return s
        

    return ""

n = int(input())
for _ in range(n):
    insert(input())

m = int(input())
for _ in range(m):
    busqueda = input()
    # print("Busco",busqueda)
    node = walk(busqueda)
    # print(node)
    if node is None:
        print()
        continue
    # print("Explorando, encontré",explore(node))
    print(busqueda+explore(node))