import sys

ins = sys.stdin.read().split()

def inst(code):
    n = len(code)   
    for p in range(1, n+1):
        for start in range(p):
            req = set(code[start::p])-{"?"}
            if len(req) > 1:
                break
        else:
            return p
    return n
print(sum(inst(code) for code in ins))
ins = [''.join(ins)]
print(sum(inst(code) for code in ins))
