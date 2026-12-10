import heapq
from collections import deque

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
INF = float("inf")

def solve(zone):
    H, W = len(zone), max(len(row) for row in zone)
    grid = [row.ljust(W, "#") for row in zone]
    wall = lambda r, c: not (0 <= r < H and 0 <= c < W) or grid[r][c] == "#"

    robots, shelters = [], []
    for r in range(H):
        for c in range(W):
            if grid[r][c] == "@":
                robots.append(r * W + c)
            elif grid[r][c] == "S":
                shelters.append(r * W + c)

    # move[d][cell] -> cell after broadcasting direction d
    move = []
    for dr, dc in DIRS:
        table = list(range(H * W))
        for r in range(H):
            for c in range(W):
                if not wall(r, c) and not wall(r + dr, c + dc):
                    table[r * W + c] = (r + dr) * W + (c + dc)
        move.append(table)

    # distance from every cell to its shelter (compartments are sealed,
    # so a multi-source BFS from all shelters gives each robot its own)
    dist = [INF] * (H * W)
    q = deque(shelters)
    for s in shelters:
        dist[s] = 0
    while q:
        cur = q.popleft()
        r, c = divmod(cur, W)
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if not wall(nr, nc) and dist[nr * W + nc] == INF:
                dist[nr * W + nc] = dist[cur] + 1
                q.append(nr * W + nc)

    # Part 1: robots move independently, so just add their distances
    part1 = sum(dist[p] for p in robots)

    # Part 2: A* over joint robot positions
    def h(state):
        return max(dist[p] for p in state)

    start = tuple(robots)
    best = {start: 0}
    pq = [(h(start), 0, start)]
    while pq:
        f, negg, state = heapq.heappop(pq)
        g = -negg
        if g > best[state]:
            continue            # stale queue entry
        if f == g:              # h == 0 -> every robot is on a shelter
            return part1, g
        ng = g + 1
        for mv in move:
            nxt = tuple(mv[p] for p in state)
            if nxt == state:    # no robot moved, wasted instruction
                continue
            if ng < best.get(nxt, INF):
                best[nxt] = ng
                heapq.heappush(pq, (ng + h(nxt), -ng, nxt))
    raise ValueError("no solution")

with open("Day 10/input.txt") as f:
    zones = [b.splitlines() for b in f.read().strip().split("\n\n")]

part1_total = 1
part2_total = 1
for zone in zones:
    p1, p2 = solve(zone)
    part1_total *= p1
    part2_total *= p2
print("Part 1:", part1_total)
print("Part 2:", part2_total)