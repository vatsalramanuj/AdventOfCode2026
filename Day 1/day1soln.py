from collections import Counter

with open("input.txt") as f:
    data = f.read().splitlines()

counts = Counter(data)
sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
most_common = [num for num, count in sorted_counts[:3]]
least_common = [num for num, count in sorted_counts[-3:]]
print("Most common numbers:", most_common)
print("Least common numbers:", least_common)
part1 = 1
part2 = 1

for num in most_common:
    part1 *= int(num)

for num in least_common:
    part2 *= int(num)

print("Output for part 1:", part1)
print("Output for part 2:", part2)