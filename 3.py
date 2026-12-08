import sys

data = [list(x) for line in sys.stdin for x in line.split()]
trees = {(r, c) for r, row in enumerate(data) for c, ch in enumerate(row) if ch == "#"}

total = 0
for r,c in trees:
    for r2, c2 in trees:
        if r2 == r and c2 > c:
            dr = c2 - c
            if (r+dr, c) in trees and (r+dr, c2) in trees:
                total += 1
print(total)             

total = 0
for r, c in trees:
    for r2, c2 in trees:
        dr, dc = r2 - r, c2 - c
        if (dr or dc) and (r-dc, c+dr) in trees and (r2-dc, c2+dr) in trees:
            total += 1
print(total//4)
