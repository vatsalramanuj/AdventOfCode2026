import numpy as np

lines = [l.split() for l in open("Day 7/input.txt").read().splitlines()]

names = sorted({l[0] for l in lines}
               | {l[4] for l in lines if l[3] == "from"}
               | {n for l in lines if l[2] == "between" for n in (l[3], l[5])})
idx = {n: i for i, n in enumerate(names)}
N = len(names)

rows, bx, by = [], [], []
def eq(coefs, rx, ry):
    r = np.zeros(N)
    for n, c in coefs: r[idx[n]] += c
    rows.append(r); bx.append(rx); by.append(ry)

for l in lines:
    if l[2] == "at":
        x, y = map(int, l[3].split(","))
        eq([(l[0], 1)], x, y)
    elif l[3] == "from":
        dx, dy = map(int, l[2].split(","))
        eq([(l[0], 1), (l[4], -1)], dx, dy)
    elif l[2] == "between":
        eq([(l[0], 2), (l[3], -1), (l[5], -1)], 0, 0)

A = np.array(rows)
sx, *_ = np.linalg.lstsq(A, bx, rcond=None)
sy, *_ = np.linalg.lstsq(A, by, rcond=None)

# sanity checks
print("max residual:", abs(A @ sx - bx).max(), abs(A @ sy - by).max())  # ~0 => consistent
# a node is uniquely determined only if it has no freedom in the nullspace
_, S, Vt = np.linalg.svd(A)
null = Vt[np.sum(S > 1e-9):]
for n in ("SHOVEL", "X"):
    print(n, round(sx[idx[n]]), round(sy[idx[n]]),
          "determined" if np.allclose(null[:, idx[n]], 0) else "UNDERDETERMINED")