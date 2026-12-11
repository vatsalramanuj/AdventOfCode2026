with open("Day 11/input.txt") as f:
    data = f.read().splitlines()

acc = 2026

for line in data:
    elems = line.split()
    if elems[3] == "-":
        if len(elems) > 5:
            cond = elems[-2]
            cond_number = int(elems[-1])
            if cond == "<":
                if acc < cond_number:
                    acc = int(elems[2]) - acc
            else:
                if acc > cond_number:
                    acc = int(elems[2]) - acc
        else:
            acc = int(elems[2]) - acc
    else:
        if len(elems) > 5:
            cond = elems[-2]
            cond_number = int(elems[-1])
            if cond == "<":
                if acc < cond_number:
                    acc = int(elems[4]) + acc
            else:
                if acc > cond_number:
                    acc = int(elems[4]) + acc
        else:
            acc = int(elems[4]) + acc
print(acc)

out = [[2026,0]]
rev_data = []
for line in data[::-1]:
    elems = line.split()

    op = elems[3]
    X = int(elems[4]) if op == "+" else int(elems[2])

    if len(elems) == 5:
        rev_data.append((op, X, None, None))
    else:
        rev_data.append((op, X, elems[-2], int(elems[-1])))
solns = set()
visited = set()
while out:
    num, line_num = out.pop()
    if (num, line_num) in visited:
        continue

    visited.add((num, line_num))
    curr_line = line_num
    dead_end = False
    for line in rev_data[line_num:]:
        if curr_line != line_num:
            if (num, curr_line) in visited:
                dead_end = True
                break
            visited.add((num, curr_line))
        # elems = line.split()
        if line[-1] == None:
            if line[0] == "+":
                num -= line[1]
            else:
                num = line[1] - num
            
        else:
            cond = line[2]
            Y = line[-1]
            X = line[1]
            if line[0] == "+":
                if cond == "<":
                    if num - X < Y and num >= Y:
                        out.append([num, curr_line+1])
                        num -= X
                    elif num - X < Y:
                        num -= X
                    elif num >= Y:
                        pass
                    else:
                        dead_end = True
                        break
                else:
                    if num - X > Y and num <= Y:
                        out.append([num, curr_line+1])
                        num -= X
                    elif num - X > Y:
                        num -= X
                    elif num <= Y:
                        pass
                    else:
                        dead_end = True
                        break
            else:
                if cond == "<":
                    if X-num < Y and num >= Y:
                        out.append([num, curr_line+1])
                        num = X-num
                    elif X-num < Y:
                        num = X-num
                    elif num >= Y:
                        pass
                    else:
                        dead_end = True
                        break
                else:
                    if X-num > Y and num <= Y:
                        out.append([num, curr_line+1])
                        num = X-num
                    elif X-num > Y:
                        num = X-num
                    elif num <= Y:
                        pass
                    else:
                        dead_end = True
                        break
        curr_line += 1
    if not dead_end:
        solns.add(num)
print(len(solns))