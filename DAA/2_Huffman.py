import heapq

class Node:
    def __init__(self,f,s,l=None,r=None):
        self.freq=f; self.symbol=s; self.left=l; self.right=r; self.huff=""
    def __lt__(self,o): return self.freq<o.freq

def printNodes(n,val=""):
    val+=n.huff
    if n.left: printNodes(n.left,val)
    if n.right: printNodes(n.right,val)
    if not n.left and not n.right: print(n.symbol,"->",val)

chars=["a","b","c","d","e","f"]
freq=[5,9,12,13,16,45]
heap=[]

for c,f in zip(chars,freq):
    heapq.heappush(heap,Node(f,c))

while len(heap)>1:
    l=heapq.heappop(heap)
    r=heapq.heappop(heap)
    l.huff="0"; r.huff="1"
    heapq.heappush(heap,Node(l.freq+r.freq,l.symbol+r.symbol,l,r))

printNodes(heap[0])
