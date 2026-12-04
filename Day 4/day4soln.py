with open("Day 4/input.txt") as f:
    data = f.read().splitlines()


num_instructions = 0
for code in data:
    no_ques_code = code.replace("?", "")
    if len(set(code)) == 1:
        num_instructions += 1
    elif len(set(no_ques_code)) == 1:
        num_instructions += 1
    else:
        for i in range(1, len(code)+1):
            subs = ["?"]*i
            done = True
            for k in range(len(code)):
                if subs[k % i] == "?":
                    subs[k % i] = code[k]
                elif (subs[k % i] != code[k]) and (code[k] != "?"):
                    done = False
                    break
            if done:
                break
        num_instructions += i

print(num_instructions)

# part 2:

flat_data = ""
for code in data:
    flat_data += code
for i in range(1, len(flat_data)+1):
    subs = ["?"]*i
    done = True
    for k in range(len(flat_data)):
        if subs[k % i] == "?":
            subs[k % i] = flat_data[k]
        elif (subs[k % i] != flat_data[k]) and (flat_data[k] != "?"):
            done = False
            break
    if done:
        break
print(i)