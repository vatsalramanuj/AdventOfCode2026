with open("Day 3/input.txt") as f:
    data = f.read().splitlines()
# data = [
# '#######',
# '#######',
# '#######',
# '#######',
# '#######',
# '#######',
# '#######'
# ]
num_squares = 0
m = len(data)
n = len(data[0])
for i in range(m-1):
    for j in range(n-1):
        if data[i][j] != "#":
            continue
        for step in range(1,min(n-i, m-j)):
            if data[i][j] == data[i+step][j] == data[i][j+step] == data[i+step][j+step] == "#":
                num_squares += 1

print(num_squares)

num_rotated_squares = 0

trees = [
    (i, j)
    for i in range(m)
    for j in range(n)
    if data[i][j] == "#"
]

num_squares = 0

for idx, (i1, j1) in enumerate(trees):
    for i2, j2 in trees[idx + 1:]:

        # Only consider down-right pairs
        if i1 > i2 or j1 >= j2:
            continue

        dx = j2 - j1
        dy = i2 - i1

        # Rotate the connecting vector by 90 degrees
        p3 = (i1 + dx, j1 - dy)
        p4 = (i2 + dx, j2 - dy)

        if (0 <= p3[0] < m and 0 <= p3[1] < n
            and 0 <= p4[0] < m and 0 <= p4[1] < n):

            if data[p3[0]][p3[1]] == "#" and data[p4[0]][p4[1]] == "#":
                num_squares += 1

print(num_squares)