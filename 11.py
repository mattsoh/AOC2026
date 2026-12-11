from functools import cache
import sys
from collections import deque
import sympy as sp
import math

acc = 2026

inst = [line for line in sys.stdin.read().splitlines()]

for i in inst:
    if "if" in i:
        i += " else acc"
    exec(i)
    
print(acc)


acc = sp.Symbol("acc")

@cache
def inv(exp):
    lhs, rhs = exp.split("=")
    orig = sp.sympify(rhs.strip(), locals={"acc": acc})
    x = sp.Symbol("x")
    result = sp.solve(orig-x, acc)[0]
    return sp.lambdify(x, result, modules="math")

def cut(lo, hi, op, t):
    if op == "<":
        return (lo, min(hi, t-1)), (max(lo, t), hi)
    return (max(lo, t+1), hi), (lo, min(hi, t))

poss = [(2026, 2026)]

for ins in inst[::-1]:
    nxt = []
    if "if" in ins:
        trans, cond = ins.split(' if ')
        transinv = inv(trans)
        _, op, t = cond.split()
        t = int(t)
        for i, j in poss:
            ni, nj = sorted((transinv(i), transinv(j)))
            yes, _ = cut(ni, nj, op, t)
            _, no = cut(i, j, op, t)
            nxt += [yes, no]
    else:
        transinv = inv(ins)
        for i, j in poss:
            nxt.append(tuple(sorted((transinv(i), transinv(j)))))
    poss = []
    for i, j in sorted(r for r in nxt if r[0] <= r[1]):
        if poss and i <= poss[-1][1] + 1:
            poss[-1] = (poss[-1][0], max(poss[-1][1], j))
        else:
            poss.append((i, j))
    
print(sum(j-i+1 for i,j in poss))