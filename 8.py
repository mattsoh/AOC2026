from bisect import bisect_right

seed = input().split()[-1]
start = int(input().split()[-1])
lenn = int(input().split()[-1])

def solve(seed,start,lenn):
    ans = []

    ls = [len(seed)]
    while ls[-1] < start + lenn -1:
        ls.append(ls[-1] + len(ls))

    for i in range(start-1, start-1+lenn):
        while i >= len(seed):
            n = bisect_right(ls, i)
            k = i - ls[n-1]
            i = 2*(n-1) - k
        ans.append(seed[i])
        
    print(''.join(ans))

solve(seed,start,lenn)
solve(seed,start+100000000000000, lenn)