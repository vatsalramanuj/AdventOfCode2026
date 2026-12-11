from collections import defaultdict

with open("Day 7/input.txt") as f:
    data = f.read().splitlines()

# print(data)
split_data = []
for line in data:
    split_data.append(line.split())

"""
3 types of instructions:
    1. A is at x,y
    2. B is x,y from C
    3. D is between E and F
"""

grid = {}
visited = set()
extra_bw = []

extra_bw = [
    [line[0], line[-3], line[-1]]
    for line in split_data
    if line[2] == "between"
]

equivalent = defaultdict(set)
from_lines = [line for line in split_data if line[3] == "from"]

def find_equivalents():
    """Recompute equivalences using groups. Returns True if anything new was found."""
    parent = {}
    def find(n):
        parent.setdefault(n, n)
        while parent[n] != n:
            parent[n] = parent[parent[n]]
            n = parent[n]
        return n
    def union(p, q):
        rp, rq = find(p), find(q)
        if rp != rq:
            parent[rp] = rq
            return True
        return False

    for k, vs in equivalent.items():          # start from what we already know
        for v in vs:
            union(k, v)

    changed = True
    while changed:
        changed = False

        # between lines
        for i, (a, b, c) in enumerate(extra_bw):
            for oa, ob, oc in extra_bw[:i]:
                if {find(b), find(c)} == {find(ob), find(oc)}:
                    changed |= union(a, oa)
                if find(a) == find(oa):
                    if find(b) == find(ob): changed |= union(c, oc)
                    if find(b) == find(oc): changed |= union(c, ob)
                    if find(c) == find(ob): changed |= union(b, oc)
                    if find(c) == find(oc): changed |= union(b, ob)

        # from lines
        for i, l1 in enumerate(from_lines):
            a, d1, b = l1[0], tuple(map(int, l1[2].split(","))), l1[-1]
            for l2 in from_lines[i+1:]:
                c, d2, d = l2[0], tuple(map(int, l2[2].split(","))), l2[-1]
                if d1 == d2:
                    if find(b) == find(d): changed |= union(a, c)
                    if find(a) == find(c): changed |= union(b, d)
                if d1 == (-d2[0], -d2[1]):
                    if find(a) == find(d): changed |= union(b, c)
                    if find(b) == find(c): changed |= union(a, d)

    # rebuild the dict from the groups
    groups = defaultdict(set)
    for n in list(parent):
        groups[find(n)].add(n)
    before = sum(len(v) for v in equivalent.values())
    equivalent.clear()
    for g in groups.values():
        if len(g) > 1:
            for n in g:
                equivalent[n] = g - {n}
    return sum(len(v) for v in equivalent.values()) > before

find_equivalents()

for line in split_data.copy():
    if line[2] == "at":
        coords = line[-1].split(",")
        grid[line[0]] = (int(coords[0]), int(coords[1]))
        visited.add(line[0])
        split_data.remove(line)
while ("SHOVEL" not in visited) or ("X" not in visited):
    old_len = len(visited)
    for line in split_data.copy():
        if line[3] == "from" and line[-1] in visited:
            delta = line[2].split(",")
            grid[line[0]] = (grid[line[-1]][0] + int(delta[0]), grid[line[-1]][1] + int(delta[1]))
            visited.add(line[0])
            split_data.remove(line)
        elif line[3] == "from" and line[0] in visited:
            delta = line[2].split(",")
            grid[line[-1]] = (grid[line[0]][0] - int(delta[0]), grid[line[0]][1] - int(delta[1]))
            visited.add(line[-1])
            split_data.remove(line)
        if line[2] == "between":
            a, b, c = line[0], line[-3], line[-1]

            if b in visited and c in visited and a not in visited:
                grid[a] = (
                    (grid[b][0] + grid[c][0]) // 2,
                    (grid[b][1] + grid[c][1]) // 2
                )
                visited.add(a)
                split_data.remove(line)

            elif a in visited and c in visited and b not in visited:
                grid[b] = (
                    2 * grid[a][0] - grid[c][0],
                    2 * grid[a][1] - grid[c][1]
                )
                visited.add(b)
                split_data.remove(line)

            elif a in visited and b in visited and c not in visited:
                grid[c] = (
                    2 * grid[a][0] - grid[b][0],
                    2 * grid[a][1] - grid[b][1]
                )
                visited.add(c)
                split_data.remove(line)

            
    for name, equivalents in equivalent.items():
        if name in visited:
            for other in equivalents:
                if other not in visited:
                    grid[other] = grid[name]
                    visited.add(other)

    if len(visited) == old_len:
        if find_equivalents():      # new equivalences found, so try again
            continue
        print("STUCK!")
        print("Unresolved instructions:")
        for line in split_data:
            print(line)
        break
    print(visited)
    print(len(visited))
    print(equivalent)
print(grid["SHOVEL"])
print(grid["X"])