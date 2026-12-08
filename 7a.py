# unfortunately this only gets you through part 1

import sys
from fractions import Fraction
from functools import cache

rules = {}

for line in sys.stdin.read().splitlines():
    w = line.split()
    if 'is at' in line:
        x,y = [Fraction(int(i)) for i in w[3].split(',')]
        rules[w[0]] = (0, (x,y))
    elif 'between' in line:
        rules[w[0]] = (1, w[3], w[5])
    else:
        dx, dy = [int(i) for i in w[2].split(',')]
        rules[w[0]] = (2, (dx, dy), w[4])

@cache
def dfs(x):
        rule = rules[x]
        if rule[0] == 0:
            return rule[1]
        elif rule[0] == 1:
            ax, ay = dfs(rule[1])
            bx, by = dfs(rule[2])
            return (ax + bx) / 2, (ay + by) / 2
        else:
            (dx, dy), ref = rule[1:]
            x, y = dfs(ref)
            return (x +dx, y + dy)

sx, sy = dfs("SHOVEL")
print(f"{int(sx)},{int(sy)}")