with open("Day 5/input.txt") as f:
    data = f.read().split(" ")

def arrow(input, n1, n2):
    return int(str(input).replace(str(n1), str(n2)))

def star(input, n):
    return input*n

def slash(input, n):
    return int(input/n)

def empty(input, n):
    return int(str(input) + str(n))

def oct(input):
    out = ""
    while input > 0:
        out = str(input%8) + out
        input = input//8
    if out:
        return int(out)
    return 0

def bksp(input):
    s = str(input)
    if len(s) == 1:
        return 0
    s = s[:-1]
    return int(s)

def assign_function(initial_value, input_string):
    if len(input_string) == 3:
        return empty(initial_value, int(input_string[1]))
    elif len(input_string) == 4:
        if input_string[1] == "*":
            return star(initial_value, int(input_string[2]))
        else:
            return slash(initial_value, int(input_string[2]))
    elif len(input_string) == 5:
        return oct(initial_value)
    else:
        if input_string == "[bksp]":
            return bksp(initial_value)
        else:
            return arrow(initial_value, int(input_string[1]), int(input_string[-2]))


possible_numbers = []
for instruction_i in data:
    val1 = assign_function(0, instruction_i)
    if val1 not in possible_numbers:
        possible_numbers.append(val1)
    for instruction_j in data:
        val2 = assign_function(val1, instruction_j)
        if val2 not in possible_numbers:
            possible_numbers.append(val2)
        for instruction_k in data:
            val3 = assign_function(val2, instruction_k)
            if val3 not in possible_numbers:
                possible_numbers.append(val3)
print(sum(possible_numbers))



# part 2

visited = {0} 
queue = [0]

while queue:
    initial_number = queue.pop()

    for instruction in data:
        val = assign_function(initial_number, instruction)
        if val not in visited and val < 10_000:
            visited.add(val)
            queue.append(val)
print(sum(visited))