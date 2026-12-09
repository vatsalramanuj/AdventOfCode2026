import sys
sys.setrecursionlimit(100000)

with open("Day 9/input.txt") as f:
    data = f.read().splitlines()

m = len(data)
n = len(data[0])
border_data = ["#"*(n+2)] + ["#" + row + "#" for row in data] + ["#"*(n+2)]

d = {
    (0,0,1,1): "-", (-1,0,1,1): "-", (0,-1,1,1): "-",
    (0,1,0,1): "F", (-1,1,0,1): "F", (0,1,-1,1): "F",
    (0,1,1,0): "7", (-1,1,1,0): "7", (0,1,1,-1): "7",
    (1,0,0,1): "L", (1,-1,0,1): "L", (1,0,-1,1): "L",
    (1,0,1,0): "J", (1,-1,1,0): "J", (1,0,1,-1): "J",
    (1,1,0,0): "|", (1,1,-1,0): "|", (1,1,0,-1): "|",
    (0,0,-1,-1): "|", (1,0,-1,-1): "|", (0,1,-1,-1): "|", (1,1,-1,-1): "|",
    (0,-1,0,-1): "J", (1,-1,0,-1): "J", (0,-1,1,-1): "J", (1,-1,1,-1): "J",
    (0,-1,-1,0): "L", (1,-1,-1,0): "L", (0,-1,-1,1): "L", (1,-1,-1,1): "L",
    (-1,0,0,-1): "7", (-1,1,0,-1): "7", (-1,0,1,-1): "7", (-1,1,1,-1): "7",
    (-1,0,-1,0): "F", (-1,1,-1,0): "F", (-1,0,-1,1): "F", (-1,1,-1,1): "F",
    (-1,-1,0,0): "-", (-1,-1,0,1): "-", (-1,-1,1,0): "-", (-1,-1,1,1): "-"
}

def get_check(border_data, i, j):   # your check code, unchanged
    check = [0,0,0,0] # [up, down, left, right]
    if border_data[i-1][j] == "#" or border_data[i-1][j] == "J" or border_data[i-1][j] == "L" or border_data[i-1][j] == "-":
        check[0] = -1
    elif border_data[i-1][j] == "F" or border_data[i-1][j] == "7" or border_data[i-1][j] == "|":
        check[0] = 1
    if border_data[i+1][j] == "#" or border_data[i+1][j] == "7" or border_data[i+1][j] == "F" or border_data[i+1][j] == "-":
        check[1] = -1
    elif border_data[i+1][j] == "L" or border_data[i+1][j] == "J" or border_data[i+1][j] == "|":
        check[1] = 1
    if border_data[i][j-1] == "#" or border_data[i][j-1] == "J" or border_data[i][j-1] == "7" or border_data[i][j-1] == "|":
        check[2] = -1
    elif border_data[i][j-1] == "F" or border_data[i][j-1] == "L" or border_data[i][j-1] == "-":
        check[2] = 1
    if border_data[i][j+1] == "#" or border_data[i][j+1] == "L" or border_data[i][j+1] == "F" or border_data[i][j+1] == "|":
        check[3] = -1
    elif border_data[i][j+1] == "7" or border_data[i][j+1] == "J" or border_data[i][j+1] == "-":
        check[3] = 1
    return check

def deduce(border_data):            # your while loop, plus a contradiction check
    border_data = border_data[:]
    changes = 1
    while changes > 0:
        changes = 0
        for i in range(1, m+1):
            for j in range(1, n+1):
                if border_data[i][j] == ".":
                    check = get_check(border_data, i, j)
                    if check.count(1) > 2 or check.count(-1) > 2:   # NEW
                        return None
                    t_check = tuple(check)
                    if t_check in d:
                        border_data[i] = border_data[i][:j] + d[t_check] + border_data[i][j+1:]
                        changes += 1
    return border_data

DIRS = {"|": [(-1,0),(1,0)], "-": [(0,-1),(0,1)], "F": [(1,0),(0,1)],
        "7": [(1,0),(0,-1)], "L": [(-1,0),(0,1)], "J": [(-1,0),(0,-1)]}
IDX = {(-1,0): 0, (1,0): 1, (0,-1): 2, (0,1): 3}   # same order as check
total_traces = sum(len(r) - r.count("#") for r in data)

def has_small_loop(board):
    seen = set()
    for i in range(1, m+1):
        for j in range(1, n+1):
            if board[i][j] in DIRS and (i, j) not in seen:
                prev, cur, length = None, (i, j), 0
                while True:
                    seen.add(cur)
                    length += 1
                    ch = board[cur[0]][cur[1]]
                    nxt = [(cur[0]+di, cur[1]+dj) for di, dj in DIRS[ch]]
                    nxt = nxt[0] if nxt[0] != prev else nxt[1]
                    prev, cur = cur, nxt
                    if cur == (i, j):
                        if length < total_traces:
                            return True
                        break
                    if board[cur[0]][cur[1]] not in DIRS or cur in seen:
                        break
    return False

def solve(board):
    if board is None or has_small_loop(board):
        return None
    for i in range(1, m+1):
        for j in range(1, n+1):
            if board[i][j] == ".":
                check = get_check(board, i, j)
                for shape, dirs in DIRS.items():
                    ks = [IDX[x] for x in dirs]
                    if any(check[k] == -1 for k in ks): continue
                    if any(check[k] == 1 and k not in ks for k in range(4)): continue
                    new = board[:]
                    new[i] = new[i][:j] + shape + new[i][j+1:]
                    res = solve(new)
                    if res is not None:
                        return res
                return None
    return board   # no "." left and no small loop -> single loop

border_deduced = deduce(border_data)
solved = solve(border_deduced)
deduced = [row[1:-1] for row in border_deduced[1:-1]]
final_output = [row[1:-1] for row in solved[1:-1]]


def find_cost(board):
    cost = 0
    cost_dict = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        ".": 0,
        "#": 0
    }
    for i in range(m):
        for j in range(n):
            cost += cost_dict[board[i][j]] * (i+1+j*1000)

    return cost

print(find_cost(deduced))
print(find_cost(final_output))
