import sys
from collections import deque
import networkx as nx
from itertools import combinations

grid = {c + r*1j: ch for r, line in enumerate(sys.stdin.read().splitlines()) for c, ch in enumerate(line)}
SHAPES = {'|': {1j, -1j}, '-': {1, -1}, 'F': {1, 1j},'7': {-1, 1j}, 'L': {1, -1j}, 'J': {-1, -1j}}
COST = {'|': 2, '-':3, 'F': 5, '7':7, 'L':11,'J':13}

G = nx.Graph()
G.add_nodes_from(p for p, ch in grid.items() if ch != '#')
G.add_edges_from([(p, p+d) for p in G for d in (1, 1j) if p+d in G])

for p in G:
    if grid[p] in SHAPES:
        G.remove_edges_from([(p, q) for q in G[p] if q-p not in SHAPES[grid[p]]])

changed = True
while changed:
    changed = False
    for p in G:
        sure = [q for q in G[p] if G.degree(q) == 2]
        if len(sure) == 2 and G.degree(p) > 2:
            G.remove_edges_from([(p, q) for q in G[p] if q not in sure])
            changed = True

def cost(G):
    total = 0
    for p in G:
        if G.degree(p) == 2:
            dirs = {q - p for q in G[p]}
            shape = next(s for s, ds in SHAPES.items() if ds == dirs)
            total += COST[shape] * int(1 + p.imag + 1000 * p.real)
    return total

print(cost(G))

n = G.number_of_nodes()
Q = deque([G])
solved = False

while Q and not solved:
    G = Q.popleft()
    ok = True
    while True:
        if any(d < 2 for _, d in G.degree):
            ok = False
            break
        changed = False

        for p in G:
            sure = [q for q in G[p] if G.degree(q) == 2]
            if len(sure) > 2:
                ok = False
                break
            if len(sure) == 2 and G.degree(p) > 2:
                G.remove_edges_from([(p, q) for q in list(G[p]) if q not in sure])
                changed = True
        if not ok: break
        if changed: continue

        C = nx.Graph((p, q) for p, q in G.edges if G.degree(p) == 2 or G.degree(q) == 2)
        if any(d > 2 for _, d in C.degree):
            ok = False
            break
        for chain in nx.connected_components(C):
            ends = [p for p in chain if C.degree(p) == 1]
            if not ends:
                if len(chain) < n:
                    ok = False
                    break
            elif 2<=len(chain)<n and G.has_edge(*ends):
                G.remove_edge(*ends)
                changed = True
        if not ok or not changed: break
    if not ok: continue

    undecided = [p for p in G if G.degree(p) > 2]
    if not undecided:
        solved = True
        break

    p = min(undecided, key=G.degree)
    sure = [q for q in G[p] if G.degree(q) == 2]
    for pair in combinations(list(G[p]), 2):
        if all(s in pair for s in sure):
            H = G.copy()
            H.remove_edges_from([(p, q) for q in G[p] if q not in pair])
            Q.append(H)

print(cost(G))