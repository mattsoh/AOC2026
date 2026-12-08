inp = [c for c in input()]


def dist(inp):
    pos = total = 0
    for i in inp:
        t = "roygbv".index(i)
        total += (t-pos-1) % 6 + 1
        pos = t
    return total
x
print(dist(inp))
print(sorted(inp, key="rvbgyo".index))
print(dist(sorted(inp, key="rvbgyo".index)))
