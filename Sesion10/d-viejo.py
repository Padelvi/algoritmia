class TrieNode:
    def __init__(self):
        self.children: dict[str,TrieNode] = {}
        self.is_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True

    def walk(self, s: str) -> TrieNode|None:
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

# DFS por recursión un tanto ineficiente
def explore(node: TrieNode):
    resultados = []

    def explore_rec(node: TrieNode, s: str = ""):
        if node.is_word:
            resultados.append(s)
        for char,child in node.children.items():
            explore_rec(child,s+char)

    explore_rec(node)
    return resultados

trie = Trie()
key = lambda word: (len(word),word)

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
    resultados = explore(node)
    print(busqueda+min(resultados,key=key))