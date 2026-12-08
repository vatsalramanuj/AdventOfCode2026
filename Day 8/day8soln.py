import numpy as np

with open("Day 8/input.txt") as f:
    data = f.read().splitlines()

seed = data[0].split(":")[1]
start = int(data[1].split(":")[1])
length = int(data[2].split(":")[1])
seed = seed[1:]


def iterate_string(s, n):
    """
    Naive approach
    """
    substring = s[n:2*n]
    return s + substring[::-1]

s = seed
n = 1
while len(s) < start+length:
    s = iterate_string(s, n)
    n += 1

print(s[start:start+length])

offset = 100000000000000 # one hundred trillion, would need ~10^7 iterations


def max_iters(seed, index):
    return np.ceil((np.sqrt(8*(index-len(seed)) + 1) - 1)/2)

def find_s_new(seed, k, n):
    """
    s_old formed after n iterations on the seed
    s_new formed after n+1 iterations on the seed
    """
    m = len(seed)
    if k < m + n*(n+1)//2:
        return k
    else:
        return m + n*(n+1)//2 - k + 2*(n+1)

output = ""
for p in range(start+offset, start+offset+length):
    while p > len(seed):
        n = max_iters(seed, p)-1
        p = find_s_new(seed, p, n)
    output += seed[int(p) - 1]

print(output)