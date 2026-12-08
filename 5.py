from collections import deque
inst = [i[1:-1] for i in input().split()]

def apply(old, ins):
    if ins.isdigit():
        return old * 10 + int(ins)
    elif ins[0] == '*':
        return old * int(ins[1])
    elif ins[0] == '/':
        return old // int(ins[1])
    elif '->' in ins:
        a, b = ins.split('->')
        return int(str(old).replace(a, b))
    elif ins == 'oct':
        return int(f"{int(old):o}")
    else:
        return old // 10

Q = deque([(0, 0)])

poss = set()

while Q:
    num, times = Q.popleft()
    # print(num,times)
    
    if times == 3:
        continue
    for nxt in inst:
        nxtnum = apply(num, nxt)
        if nxtnum not in poss:
            poss.add(nxtnum)
            Q.append((nxtnum, times+1))

print(sum(poss))
        
Q = deque([0])
poss = set()

while Q:
    num = Q.popleft()
    for nxt in inst:
        nxtnum = apply(num, nxt)
        add = nxtnum if nxtnum < 10000 else num
        if add not in poss:
            poss.add(num)
            Q.append(add)

print(sum(poss))
    
