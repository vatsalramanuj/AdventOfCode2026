# Parse once: each line becomes (op, X, cond, Y)
ops = []
with open("Day 11/input.txt") as f:
    for line in f.read().splitlines():
        e = line.split()
        op = e[3]
        X = int(e[4]) if op == "+" else int(e[2])
        if len(e) > 5:
            ops.append((op, X, e[-2], int(e[-1])))
        else:
            ops.append((op, X, None, None))

# Part 1: run forward from 2026
acc = 2026
for op, X, cond, Y in ops:
    if cond is None or (acc < Y if cond == "<" else acc > Y):
        acc = acc + X if op == "+" else X - acc
print(acc)

# Part 2: segments (lo, hi, w) mean: every acc value in [lo, hi]
# is reached by exactly w starting values
def transform(segs, op, X):
    if op == "+":
        return [(lo + X, hi + X, w) for lo, hi, w in segs]
    return [(X - hi, X - lo, w) for lo, hi, w in reversed(segs)]

def overlay(*seg_lists):
    """Add several piecewise-constant count functions together."""
    events = {}
    for segs in seg_lists:
        for lo, hi, w in segs:
            events[lo] = events.get(lo, 0) + w
            events[hi + 1] = events.get(hi + 1, 0) - w
    out, run = [], 0
    pts = sorted(events)
    for a, b in zip(pts, pts[1:]):
        run += events[a]
        if run:
            if out and out[-1][1] == a - 1 and out[-1][2] == run:
                out[-1] = (out[-1][0], b - 1, run)    # merge equal neighbours
            else:
                out.append((a, b - 1, run))
    return out

BIG = 10**30                     # stands in for infinity
segs = [(-BIG, BIG, 1)]          # every starting value, once each

for op, X, cond, Y in ops:
    if cond is None:
        segs = transform(segs, op, X)
        continue
    fire, stay = [], []
    for lo, hi, w in segs:
        if cond == "<":
            if lo <= min(hi, Y - 1):
                fire.append((lo, min(hi, Y - 1), w))
            if max(lo, Y) <= hi:
                stay.append((max(lo, Y), hi, w))
        else:
            if max(lo, Y + 1) <= hi:
                fire.append((max(lo, Y + 1), hi, w))
            if lo <= min(hi, Y):
                stay.append((lo, min(hi, Y), w))
    segs = overlay(transform(fire, op, X), stay)

print(next((w for lo, hi, w in segs if lo <= 2026 <= hi), 0))