import math


connections: dict[int, list[int]] = {}

for line in open("./inputs/day_06.txt"):
    line = line.strip()
    sp1 = line.split("-")
    a = int(sp1[0])
    b = [int(c) for c in sp1[1].split(",")]
    connections[a]=b

new_connections = connections.copy()
for k in connections.keys():
    for v in connections[k]:
        if v not in new_connections:
            new_connections[v] = []
        if k not in new_connections[v]:
            new_connections[v].append(k)
connections = new_connections

height = width = int(math.sqrt(len(connections)))

corners = {c: connections[c] for c in connections.keys() if len(connections[c]) == 2}
edges = {c: connections[c] for c in connections.keys() if len(connections[c]) == 3}
middles = {c: connections[c] for c in connections.keys() if len(connections[c]) == 4}

final_map = [set(connections.keys()) for x in range(width) for y in range(height)]

for x in range(width):
    for y in range(height):
        index = x + y * width
        neighbours = 2
        if x > 0 and x < width-1:
            neighbours+=1
        if y > 0 and y < height-1:
            neighbours+=1
        if neighbours == 2:
            final_map[index] = set(corners.keys())
        if neighbours == 3:
            final_map[index] = set(edges.keys())

def placeAndConstraint(x: int, y: int, key: int):
    index = y * width + x
    if key not in final_map[index]:
        raise Exception("Not possible placement")

    final_map[index] = set([key])

    keyConnections = connections.pop(key)

    if x > 0:
        final_map[index-1].intersection_update(keyConnections)
    if x < width-1:
        final_map[index+1].intersection_update(keyConnections)
    if y > 0:
        final_map[index-width].intersection_update(keyConnections)
    if y < height - 1:
        final_map[index+width].intersection_update(keyConnections)

    for i in range(len(final_map)):
        if key in final_map[i] and i != index:
            final_map[i].remove(key)


for y in range(height):
    for x in range(width):
        index = x + y * width

        for s in final_map[index]:
            placeAndConstraint(x, y, s)
            break
        
        
print(width//2, height//2, final_map[width//2 + (height//2) * width])

final_map = [x.pop() for x in final_map]

def mirror_hor(map: list[int]) -> list[int]:
    m = map.copy()
    for y in range(height):
        for x in range(width):
            index = x + y * width
            sindex = (width-x-1) + y * width
            m[index] = map[sindex]
    return m

def rotate_map(map: list[int]) -> list[int]:
    m = map.copy()
    wh = width // 2
    hh = height // 2
    for y in range(height):
        for x in range(width):
            index = x + y * width

            rx = (y - hh) + wh
            ry = -(x - wh) + hh

            sindex = rx + ry * width
            
            m[index] = map[sindex]

    return m

def print_stuff(masp: list[int]):
    for y in range(height):
        for x in range(width):
            index = x + y * width

            if masp[index] == 1:
                print(1, (x, y), (47-x, 30-y))
            if masp[index] == 2:
                print(2, (x, y), (29-x, 59-y))
            if masp[index] == 3:
                print(3, (x, y), (56-x, 35-y))
            if masp[index] == 2026:
                print(2026, (x + 20, y + 26))
                                        

print("1")
print_stuff(final_map)
print("2")
print_stuff(rotate_map(final_map))
print("3")
print_stuff(rotate_map(rotate_map(final_map)))
print("4")
print_stuff(rotate_map(rotate_map(rotate_map(final_map))))

final_map = mirror_hor(final_map)
print("1m")
print_stuff(final_map)
print("2m")
print_stuff(rotate_map(final_map))
print("3m")
print_stuff(rotate_map(rotate_map(final_map)))
print("4m")
print_stuff(rotate_map(rotate_map(rotate_map(final_map))))
