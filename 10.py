import sys
import networkx as nx
import  scipy.optimize as op
import heapq

total = 1
total2 = 1
for gridd in sys.stdin.read().split('\n\n'):
    # print(total, total2)
    grid = {c + r*1j: ch for r, line in enumerate(gridd.splitlines()) for c, ch in enumerate(line)}

    G = nx.Graph()
    G.add_nodes_from(p for p, ch in grid.items() if ch != '#')
    G.add_edges_from([(p, p+d) for p in G for d in (1, 1j) if p+d in G])

    # print(G[1+1j])
    
    free = {p for p, ch in grid.items() if ch != '#'}
    robots = {p for p, ch in grid.items() if ch == '@'}
    shelters = {p for p, ch in grid.items() if ch == 'S'}   

    INF = 10**9
    dists = [nx.single_source_shortest_path_length(G, s) for s in shelters]

    matrix = [[d.get(r, INF) for d in dists] for r in robots]
    ans = op.linear_sum_assignment(matrix)
    total *= sum(matrix[i][j] for i, j in zip(*ans))
    
    step = lambda s, d: tuple(p+d if p+d in free else p for p in s)
    
    seen = set()
    start = tuple(sorted((p for p, ch in grid.items() if ch == '@'), key=lambda z: (z.imag, z.real)))

    near = nx.multi_source_dijkstra_path_length(G, shelters)
    h = lambda s: max(near.get(p, INF) for p in s)

    seen = {start: 0}
    Q = [(h(start), 0, 0, start)]
    n = 0
    while Q:
        f, cost, _, front = heapq.heappop(Q)
        if f == cost:
            total2 *= cost
            break
        for d in (1,-1,1j,-1j):
            t = step(front, d)
            if cost + 1 < seen.get(t, INF):
                seen[t] = cost + 1
                n += 1
                heapq.heappush(Q, (cost+1+h(t), cost+1, n, t))
    

print(total)
print(total2)