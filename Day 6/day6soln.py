from collections import deque

with open("Day 6/input.txt") as f:
    data = f.read().splitlines()

def eccentricity(pairs, vertex):
    distances = {vertex:0}
    visited = deque([vertex])
    
    while visited:
        n = visited.popleft()
        d = distances[n]
        for n1, n2 in pairs:
            if n == n1:
                if n2 not in distances:
                    distances[n2] = d+1
                    visited.append(n2)
            elif n == n2:
                if n1 not in distances:
                    distances[n1] = d+1
                    visited.append(n1)
    print(vertex, distances[1], distances[2], distances[3], distances[2026])
    return max(distances.values())
        



vertices = {-1}

pairs = {(0,0)}

for line in data:
    l = line.split("-")
    num1 = int(l[0])
    s = l[1].split(",")
    num2 = []
    for p in s:
        num2.append(int(p))
    for num in num2:
        if (num1, num) not in pairs:
            vertices.add(num1)
            vertices.add(num)
            pairs.add((num1, num))
            pairs.add((num, num1))
pairs.remove((0,0))
vertices.remove(-1)

# print(pairs)
eccentricities = {}
min_e = 1e10
center = list(vertices)[0]
for vertex in vertices:
    e = eccentricity(pairs, vertex)
    eccentricities[vertex] = e
    print(vertex, e)
    if e < min_e:
        min_e = e
        center = vertex
print(center)

print(eccentricity(pairs, 1))
print(eccentricity(pairs, 2))
print(eccentricity(pairs, 3))

# from the above, scale of each wire is a unit

print(eccentricities)

d_1_2026 = 8
d_2_2026 = 39
d_3_2026 = 12

loc_1 = [47,30]
loc_2 = [29,59]
loc_3 = [56,35]

def equidistant_points(loc, d):
    points= []
    for x_step in range(-d, d+1):
        y_step = d - abs(x_step)
        points.append((loc[0]+x_step, loc[1]+y_step))
        if y_step != 0:
            points.append((loc[0]+x_step, loc[1]-y_step))
    return points

intersection_points = set(equidistant_points(loc_1, d_1_2026)).intersection(set(equidistant_points(loc_2, d_2_2026))).intersection(set(equidistant_points(loc_3, d_3_2026)))
print(intersection_points)

# we then iterate through submitting each of the answers