# the sympy solution which gets you all the way through both parts
# see my initial dfs solution though pls

import sys
import sympy as sp
import numpy as np

insts = sys.stdin.read().splitlines()

eqs = []
coords = {}

for inst in insts:
    words = inst.split()
    if (name:=words[0]) not in coords:
        coords[name] = sp.symbols(f"{name}_x {name}_y")
        
    x, y = coords[name]
    if "is at" in inst:
        name, xy = inst.split(" is at ")
        a, b = xy.split(',')
        # print(name,a,b)
        eqs += [x-int(a), y-int(b)]
    elif "from" in inst:
        dx, dy = map(int, words[2].split(','))
        X, Y = coords.setdefault(words[4], sp.symbols(f"{words[4]}_x {words[4]}_y"))
        eqs += [x-X-dx, y-Y-dy]
    else:
        A, B = words[3], words[5]
        for n in (A, B):
            if n not in coords:
                coords[n] = sp.symbols(f"{n}_x {n}_y")
        ax, ay = coords[A]
        bx, by = coords[B]
        eqs += [2*x-ax-bx, 2*y-ay-by]
    
vars = sum((list(pair) for pair in coords.values()), [])
(vals,) = sp.linsolve(eqs, vars)
sol = dict(zip(vars, vals))

print(f"{sol[coords["SHOVEL"][0]]},{sol[coords["SHOVEL"][1]]}")
print(f"{sol[coords["X"][0]]},{sol[coords["X"][1]]}")
        