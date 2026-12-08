import sys
from collections import Counter

nums = [int(x) for line in sys.stdin for x in line.split()]
top = Counter(nums).most_common()
print(top[0][0] * top[1][0] * top[2][0])
print(top[-1][0] * top[-2][0] * top[-3][0])
