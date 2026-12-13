import sys
import networkx as nx
from functools import cache

data = sys.stdin.read().split('\n\n\n')
n = 0

recs = {}
muns = {}
dirs = [-1, 1j, 1, -1j]
diropp = [2,3,0,1]

def dir(node):
    if node.real == 0:
        return 0
    if node.imag == n-1:
        return 1
    if node.real == n-1:
        return 2
    return 3        

def comp(G, mun=False):
    c = n // 2
    edges = [node for node in G if 0 in [node.real, node.imag] or n-1 in [node.real, node.imag]]\
        if mun else \
        [(0 + c*1j, 0), (c + (n-1)*1j, 1), (n-1 + c*1j, 2), (c + 0j, 3)]
    side = dir if mun else (lambda node: node[1])
    
    adj = {}
    
    
    for x in edges:
        lens = nx.single_source_dijkstra_path_length(G, x)
        adj[side(x)] = {}
        for y in edges:
            if x!=y and y in lens:
                adj[side(x)][side(y)] = lens[y]

    return adj

def adjf(graph):
    graph = [list(i) for i in graph.splitlines()]
    graph = {a + b*1j:graph[a][b] for b in range(n) for a in range(n)}
    G = nx.Graph() 
    G.add_nodes_from(p for p, ch in graph.items() if ch != '#')
    G.add_edges_from([(p, p+d) for p in G for d in dirs if p+d in G])
    
    return comp(G, True)

for i in data:
    room, rec, mun = i.strip().split('\n\n')
    room = room[6]
    rec = rec.splitlines()
    if n == 0:
        n = len(rec)
    # recadj = adjf(rec)
    munadj = adjf(mun)
    muns[room] = munadj
    recs[room] = rec

@cache
def build(room, layer=0):
    if layer == 9:
        return muns[room]
    graph = recs[room]
    G = nx.Graph()
    G.add_nodes_from((a + b*1j, x) for x in range(4) for b in range(n) for a in range(n))
    for a in range(n):
        for b in range(n):
            sub = build(graph[a][b], layer+1)
            for x in sub:
                for y, w in sub[x].items():
                    G.add_edge((a + b*1j, x), (a + b*1j, y), weight=w)
    for pos, d in list(G):
        nxt = (pos + dirs[d], diropp[d])
        if nxt in G:
            G.add_edge((pos,d), nxt, weight=1)
    
    return comp(G)

G = build('T')  
print(G[3][1])