from collections import deque

with open("Day 10/input.txt") as f:
    data = f.read().split("\n\n")

data_zones = []
final_cost = 1
for p in range(len(data)):
    data_zones.append(data[p].splitlines())
for zone in data_zones:
    n_subzones = zone[1].count("@")
    subzone_length = (len(zone[1]) - 1) // n_subzones
    subzone_cost = 0
    for n in range(n_subzones):
        subzone = [row[n*subzone_length:(n+1)*subzone_length+1] for row in zone]
        m = len(subzone)
        n = len(subzone[0])
        d = {
            (1,1): 0
        }
        visited = deque([[1,1]])
        while visited:
            x,y = visited.popleft()
            next_points = [[x+1,y], [x, y+1], [x-1,y], [x, y-1]]
            for next in next_points:
                if subzone[next[0]][next[1]] == "." or subzone[next[0]][next[1]] == "S":
                    t_next = tuple(next)
                    if t_next not in d:
                        visited.append(next)
                        d[t_next] = d[(x,y)] + 1
        cost = d[m-2,n-2]
        subzone_cost += cost
    final_cost*=subzone_cost
print(final_cost)

def step(pos, d, zone):
        nr, nc = pos[0] + d[0], pos[1] + d[1]
        return pos if zone[nr][nc] == "#" else (nr, nc) 
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
output = 1
for zone in data_zones:
    found = False
    robots, shelters = [], set()
    for r, row in enumerate(zone):
        for c, ch in enumerate(row):
            if ch == "@":
                robots.append((r, c))
            elif ch == "S":
                shelters.add((r, c))
    start = tuple(robots)
    seen = {start}
    q = deque([(start, 0)])
    while q:
        state, dist = q.popleft()
        for d in DIRS:
            nxt = tuple(step(p, d, zone) for p in state)
            if nxt in seen:
                continue
            if all(p in shelters for p in nxt):
                out = dist + 1
                output*=out
                found = True
                break
            seen.add(nxt)
            q.append((nxt, dist + 1))
        if found:
            break
print(output)