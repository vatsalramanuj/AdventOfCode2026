with open("Day 2/input.txt") as f:
    data = f.read()

colors = "roygbv"
num_steps = 0
current_pos = "r"

for c in data:
    idx = colors.index(c)
    curr_idx = colors.index(current_pos)
    current_pos = c
    if curr_idx < idx:
        num_steps += idx - curr_idx
    else:
        num_steps += 7 + idx - curr_idx - 1

print(num_steps)

inv_colors = "rvbgyo"          # Optimal arrangement for maximum steps
max_possible_steps = 0
s = set(data)
for col in s:
    max_possible_steps += 6*(data.count(col) - 1)
to_add = 6
for c in inv_colors:
    if c in s:
        max_possible_steps += to_add
        to_add = 5
    else:
        to_add -= 1

print(max_possible_steps)
    