import sys
import networkx as nx 
import sympy as sp

lines = [i.split('-') for i in sys.stdin.read().splitlines()]
G = nx.Graph()
for line in lines:
    s, e = line
    s = int(s)
    e = [int(i) for i in e.split(',')]
    for i in e:
        G.add_edge(s, i)

print(nx.center(G)[0])

# Global points are points that anchor the graph with actual coordinates
# Local points are what we define to be points relative to each other (or in this case we use P, the first reference point)

# This means we can scale the local points to the actual coordinates

known  = {1: (47, 30), 2: (29,59), 3: (56,35)} # known global points

A, *others = [n for n in G if G.degree(n) == 2] # 4 corners of the graph. we take one and let that be A
# print(A, others)
dA = nx.shortest_path_length(G, A) # dist of every point to corner A

# Now to calculate local coordinates, we get a second corner point that is level with A.

B = min(others, key=dA.get) # corner B is adjacent to A along one side, i.e. let A be at (0,0) and B be at (W, 0)
# We don't want B to be diagonally opposite because we then can't separate x and y when solving
# Horizontal distance will always be shorter than diagonal so we just use min
dB = nx.shortest_path_length(G, B) # dist to corner B
# print(A, dA, B, dB)
W = dA[B] # horizontal distance of B from A. From previously, y-diff is 0.

# Now a bit of simultaenous equations:

# For any light, dA = x + y, dB = (W - x) + y

# solve for x and y
x, y = sp.symbols('x y')
da, db = sp.symbols('da db')
sol = sp.solve([sp.Eq(da, x+y), sp.Eq(db, W-x+y)], [x, y])
fx = sp.lambdify((da, db), sol[x])
fy = sp.lambdify((da, db), sol[y])
# x = (dA - dB + W) / 2
# y = (dA + dB - W) / 2

local = {n: (int(fx(dA[n], dB[n])), int(fy(dA[n], dB[n]))) for n in G}

(P, (px, py)), (Q, (qx, qy)) = list(known.items())[:2] # global known points. We only need two
ldx, ldy = local[Q][0] - local[P][0], local[Q][1] - local[P][1] # local diff
gdx, gdy = qx - px, qy - py # global diff

if abs(ldx//gdy) and abs(ldy//gdx): # swap if needed
    ldx, ldy = ldy, ldx
    swap = True
else:
    swap = False
    
sx, sy = gdx//ldx, gdy//ldy  # scale factor is just global / local diff

def get(n): 
    dx = local[n][0] - local[P][0]
    dy = local[n][1] - local[P][1]
    if swap:
        dx, dy = dy, dx
    return px + sx*dx, py + sy*dy # scaling
 

ans = get(2026)
print(f"{ans[0]},{ans[1]}")