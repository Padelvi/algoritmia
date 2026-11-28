from collections import deque

class TrieNode:
    def __init__(self):
        self.children: dict[str,TrieNode] = {}
        self.is_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True

    def walk(self, s: str):
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

# Exploración de la rama correcta del Trie usando BFS
def explore(ini: TrieNode) -> str:
    q = deque([("",ini)])
    while q:
        s,node = q.popleft()

        if node.is_word:
            return s

        for char in sorted(node.children.keys()):
            nd = node.children[char]
            q.append((s+char,nd))

    del q
    return ""

trie = Trie()

n = int(input())
for _ in range(n):
    trie.insert(input())

m = int(input())
for _ in range(m):
    busqueda = input()
    node = trie.walk(busqueda)
    if node is None:
        print()
        continue
    print(busqueda+explore(node))