from collections import deque
from enum import Enum
import heapq


path = "./inputs/day_12.txt"
# path = "./inputs/day_12_test.txt"
# path = "./inputs/day_12_test2.txt"

input = open(path).read()

rooms = input.split("\n\n\n")

recursives = {}
mundanes = {}

width = height = 0

for room in rooms:
    sp = room.split("\n\n")
    id = sp[0][6]
    width = height = sp[1].find("\n")
    recursives[id] = sp[1].replace("\n", "")
    mundanes[id] = sp[2].replace("\n", "")

class Direction(Enum):
    UP = (width // 2, 0)
    RIGHT = (width - 1, height // 2)
    BOTTOM = (width // 2, height - 1)
    LEFT = (0, height // 2)

    def inverse(self):
        match self:
            case Direction.UP:
                return Direction.BOTTOM
            case Direction.BOTTOM:
                return Direction.UP
            case Direction.LEFT:
                return Direction.RIGHT
            case Direction.RIGHT:
                return Direction.LEFT
    
    def __str__(self):
        return self.name

    
    def __le__(self, b):
            return self.value <= b.value
    def __lt__(self, b):
            return self.value < b.value
            

def find_mundane_route(room: str) -> dict[tuple[Direction, Direction], int]:
    mx = width // 2
    my = height // 2

    mundane_room = mundanes[room]

    start_pos = [(mx,0), (width-1,my), (mx,height-1), (0,my)]
    
    shortests = {}
    for sp in start_pos:
        queue = deque([(1, sp)])
        visited = {}
        while queue:
            score, (x, y) = queue.pop()            

            if (x,y) in visited:
                continue

            visited[(x, y)] = score

            i = x + y * width
            next_neighbours = []

            

            if x > 0:
                next_neighbours.append(i-1)
            if x < width-1:
                next_neighbours.append(i+1)
            if y > 0:
                next_neighbours.append(i-width)
            if y < height - 1:
                next_neighbours.append(i+width)            
            for ni in next_neighbours:
                if mundane_room[ni] == '.':
                    queue.appendleft((score+1,(ni % width, ni // width)))


        for po in start_pos:
            if po == sp:
                continue
            if po in visited:
                minp = min(po, sp)
                maxp = max(po, sp)
                shortests[(Direction(minp), Direction(maxp))] = visited[po]
    return shortests


level_paths: dict[tuple[str, int], dict[tuple[Direction, Direction], int]] = {}
for k in mundanes:
    level_paths[(k, 0)] = find_mundane_route(k)

def move_special(x:int, y: int, t: Direction) -> tuple[int, int, Direction]:
    match t:
        case Direction.UP:
            return (x, y-1, Direction.BOTTOM)
        case Direction.RIGHT:
            return (x+1, y, Direction.LEFT)
        case Direction.BOTTOM:
            return (x, y+1, Direction.UP)
        case Direction.LEFT:
            return (x-1, y, Direction.RIGHT)
                
        

def find_level_paths(room: str, level: int) -> dict[tuple[Direction, Direction], int]:
    if (room, level) in level_paths:
        return level_paths[(room, level)]

    
    recursive_room = recursives[room]

    mx = width // 2
    my = height // 2
    start_pos = [(mx,0, Direction.UP), (width-1,my, Direction.RIGHT), (mx,height-1, Direction.BOTTOM), (0,my, Direction.LEFT)]

    queue: tuple[int, int] = []

    shortests = {}

    for sp in start_pos:
        print("start with", sp) if level == 2 else None
        queue = [(0, sp)]
        visited = {}
        while queue:
            score, (x, y, entry_dir) = heapq.heappop(queue)
            if (x, y, entry_dir) in visited:
                continue
            visited[(x, y, entry_dir)] = score
            visited[move_special(x, y, entry_dir)] = score

            # print("add", (x, y, entry_dir), "but also", move_special(x, y, entry_dir), "at", score)

            if  x not in range(width) or y not in range(height):
                continue
                        
            i = x + y * width
            
            
            letter = recursive_room[i]

            paths = find_level_paths(letter, level - 1)
            # print ( "prel", letter, "with", paths, "for", letter) if level == 2 else None
            paths = {move_special(x, y,[a for a in p if a != entry_dir][0]): b for p, b in paths.items() if entry_dir in p}

            print("letter", letter, (x,y), entry_dir, "with paths", paths) if level == 2 else None

            for p, cost in paths.items():
                # print("pushing", p)
                
                heapq.heappush(queue, (cost + score, p))

        # print(visited, sp)
        for other in start_pos:
            if other == sp:
                continue

            if other in visited:                
                minp = min(sp[2], other[2])
                maxp = max(sp[2], other[2])

                shortests[(minp, maxp)] = visited[other]
        
        if sp == (0, 1, Direction.LEFT): print(visited)
    level_paths[(room, level)] = shortests
    return shortests


# print(level_paths)
finallys = find_level_paths("T", 9)
# print("lp", level_paths)

print("X", finallys[(Direction.LEFT, Direction.RIGHT)] - 1)

