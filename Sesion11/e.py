from heapq import heappush, heappushpop

class MaxHeap:
    def __init__(self) -> None:
        self.heap = list()

    def push(self,item):
        heappush(self.heap,-item)

    def pushpop(self,item):
        return -heappushpop(self.heap,-item)

    def __getitem__(self, key):
        return -self.heap.__getitem__(key)

    def __len__(self):
        return len(self.heap)

def update(x):
    if len(lo) == len(hi):
        lo.push(heappushpop(hi, x))
    else:
        heappush(hi, lo.pushpop(x))
    return lo[0]

for _ in range(int(input())):
    lo = MaxHeap()  # max-heap
    hi = []  # min-heap (same size as or one smaller than lo)
    med = None
    
    for _ in range(int(input())):
        s = input().split()
        if len(s)==2:
            med = update(int(s[1]))
        else:
            if med is None:
                print("VACIA")
            else:
                print(med)