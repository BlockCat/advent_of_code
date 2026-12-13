import heapq
import math
from itertools import product
from collections import deque

path = "./inputs/day_10.txt"
# path = "./inputs/day_10 copy.txt"
file = open(path).read().strip()

grids = file.split("\n\n")

grids = [(g.find("\n"), g.count("\n")+1, g.replace("\n", "")) for g in grids]


def find_instructions_1(w: int, h: int, grid: list[str]) -> int:
    start_pos = [(x,y) for y in range(h) for x in range(w) if grid[x + y * w] == '@']
    # end_pos = [(x,y) for y in range(h) for x in range(w) if grid[x + y*w] == 'S']

    queue = []
    counter = 0
    for (x, y) in start_pos:
        grid[x + y * w] = '.'
        queue.append((0, x, y, counter))
        counter += 1

    completed = {}
    visited = set()
    while len(queue) > 0:
        score, x, y, id = queue.pop()
        if id in completed:
            continue
        if (x, y) in visited:
            continue

        visited.add((x, y))

        i = x + y * w
        
        if grid[i] == 'S':
            completed[id] = score

            if len(completed) == len(start_pos):                
                return sum(completed.values())
            continue

        if grid[i-1] != '#':
            queue.append((score+1, x-1, y, id))
        if grid[i+1] != '#':
            queue.append((score+1, x+1, y, id))
        if grid[i-w] != '#':
            queue.append((score+1, x, y-1, id))
        if grid[i+w] != '#':
            queue.append((score+1, x, y+1, id))

        queue = sorted(queue, reverse=True)

def mh(a, b) ->int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def find_instructions_2(w: int, h: int, grid: list[str]) -> int:
    start_pos = [(x,y) for y in range(h) for x in range(w) if grid[x + y * w] == '@']
    end_pos = [(x,y) for y in range(h) for x in range(w) if grid[x + y*w] == 'S']

    queue: tuple[int, bool, list[tuple[int,int]]] = []

    first_heur = max([mh(start_pos[i], end_pos[i]) for i in range(len(start_pos))])
    
    queue += [(first_heur, 0, True, [(x, y) for (x, y) in start_pos])]
    queue += [(first_heur, 0, False, [(x, y) for (x, y) in end_pos])]
    
    for (x, y) in start_pos:
            grid[x + y * w] = '.'
    for (x, y) in end_pos:
            grid[x + y * w] = '.'

    forward_visited: dict[list[tuple[int,int]], int] = {}
    backward_visited: dict[list[tuple[int,int]], int] = {}

    while queue:
        heur, score, forward, robots = heapq.heappop(queue)
        # print(heur, score, robots, forward)

        rkey = tuple(robots)
        if forward and rkey in forward_visited: continue

        if not forward and rkey in backward_visited: continue

        if forward:
            forward_visited[rkey] = score
        else:
            backward_visited[rkey] = score
        
        if forward and rkey in backward_visited:
            print("found", score + backward_visited[rkey])
            return score + backward_visited[rkey]

    
        if not forward and rkey in forward_visited:
            print("found", score + forward_visited[rkey])
            return score + forward_visited[rkey] 
            

        i = x + y * w

        instructions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dx, dy in instructions:
            if forward:
                next_robots = []
                for x, y in robots:
                    nx, ny = x + dx, y + dy
                    ni = nx + ny * w
                    if grid[ni] != '#':
                        next_robots.append((nx, ny))
                    else:
                        next_robots.append((x, y))
                if robots != next_robots:
                    nheur = max([mh(end_pos[i], next_robots[i]) for i in range(len(next_robots))])
                    heapq.heappush(queue, (score+1+nheur, score+1, True, next_robots))
                    
            # else:
            #     pass
            #     possible_robot_posses: list[list[tuple[int,int]]] = calculate_backwards_pos(w,h,grid,dx,dy,robots)

            #     for next_robots in possible_robot_posses:
            #         nheur = max([mh(start_pos[i], next_robots[i]) for i in range(len(next_robots))])
            #         heapq.heappush(queue, (score+1+nheur, score+1, False, next_robots))                    

def calculate_backwards_pos(w: int, h: int, grid: list[str], dx: int, dy: int, robots: list[tuple[int,int]]) -> list[list[tuple[int,int]]]:
    candidates = []

    
    for x,y in robots:
        possible_x = set()
        possible_y = set()
        # if grid[x+1,y] == '#' then it might have been at that location already. so it could remain
        posses = []
        if grid[(x + dx) + (y + dy) * w] == '#':
            possible_x.add(x)
            possible_y.add(y)
        if grid[(x-dx) + (y-dy) * w] != '#':
            possible_x.add(x-dx)
            possible_y.add(y-dy)            

        for nx in possible_x:
            for ny in possible_y:
                posses.append((nx, ny))
        
        candidates.append(posses)

    # print(grrr)
    return list(product(*candidates))


# print("y", calculate_backwards_pos(5, 1, ["#", ".", ".", ".", "#"], 1, 0, robots = [(1,0), (2,0)]))


instructions = [find_instructions_1(w,h, [c for c in g]) for (w,h,g) in grids]
print("p1", math.prod(instructions))

instructions2 = [find_instructions_2(w,h, [c for c in g]) for (w,h,g) in grids]
print(instructions2)
print("p2", math.prod(instructions2), instructions2)

o = [26, 32, 84, 411, 24] # // 32, # not 31, not 32, 27

print("p3", math.prod(o))