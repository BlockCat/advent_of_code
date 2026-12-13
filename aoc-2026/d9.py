path = "./inputs/day_09 copy.txt"
path = "./inputs/day_09.txt"
grid = [line.strip() for line in open(path).readlines()]
height = len(grid)
width = len(grid[0])

print(width, height)

grid = [line.strip() for line in open(path).read().replace("\n", "")]

solutionSpace: list[list[str]] = [[] for i in grid]

goalPathLength = width * height - grid.count("#")

def neighbours(x: int, y: int, p: str) -> list[tuple[int, int]]:
    match p:
        case '|':
            return [(x, y+1), (x, y-1)]
        case '-':
            return [(x-1, y), (x+1, y)]
        case 'F':
            return [(x+1, y), (x, y+1)]
        case '7':
            return [(x-1, y), (x, y+1)]
        case 'L':
            return [(x+1, y), (x, y-1)]
        case 'J':
            return [(x-1, y), (x, y-1)]
        case '.':
            return []
        case '#':
            return []

def calculate_possible(grid, x: int, y: int) -> list[str]:
    i = x + y * width
    if grid[i] != '.':
        return []
    possibles = ['|', 'L', '7', 'F', 'J', '-']
    left = '.'
    right = '.'
    up = '.'
    down = '.'

    if x == 0:
        left = '#'
    else:
        left = grid[i-1]
    if x == width - 1:
        right = '#'
    else:
        right = grid[i + 1]

    if y == 0:
        up = '#'
    else:
        up = grid[i - width]
    if y == height - 1:
        down = '#'
    else:
        down = grid[i + width]
    
    remove =lambda x: possibles.remove(x) if x in possibles else None    

    if left in ['#', '|', 'J', '7']:
        remove('7')
        remove('J')
        remove('-')
    if left in ['-', 'F', 'L']: 
        remove('F')
        remove('|')
        remove('L') 


    if right in ['#', '|', 'F', 'L']:
        remove('F')
        remove('L')
        remove('-')
    if right in ['-', '7', 'J']:
        remove('7') 
        remove('J')
        remove('|') 
        
    if up in ['#', '-', 'J', 'L']:
        remove('|')
        remove('L')
        remove('J')
    if up in ['|', 'F', '7']:
        remove('-')
        remove('F')
        remove('7')

    if down in ['#', 'F', '7', '-']:
        remove('|')
        remove('F')
        remove('7')
    if down in ['|', 'J', 'L']:
        remove('-')
        remove('J')
        remove('L')
    return possibles

def calculate_possible2(grid, x: int, y: int, solutionSpace: list[list[str]]) -> list[str]:
    i = x + y * width
    if grid[i] != '.':
        return []
    
    possibles = solutionSpace[i]
    assert grid[i] == '.'
    # for every still possible we need to know if placing it causes a loop

    really_possibles = []

    for p in possibles:
        ngrid = grid.copy()        
        nSolutionSpace = [n.copy() for n in solutionSpace]        
        nSolutionSpace[i] = [p]
        propagate_grid(ngrid, nSolutionSpace)

        # result = is_single_path(ngrid)
        c, visited = has_completed_path(ngrid, (x,y))
        
        if c:
            if len(visited) == goalPathLength:
                print("p2", calculate_grid_time(ngrid))
                return [p]
        else:
            really_possibles.append(p)
    
    return really_possibles

def redefine_solutionspace(grid, solutionSpace: list[list[str]]):
    for y in range(height):
        for x in range(width):
            i = x + y * width
            if grid[i] == '.':                
                solutionSpace[i] = calculate_possible(grid, x,y)
            else:
                solutionSpace[i] = []

def redefine_solutionspace2(grid, solutionSpace: list[list[str]]):
    for y in range(height):
        for x in range(width):
            i = x + y * width
            if grid[i] == '.':                
                solutionSpace[i] = calculate_possible2(grid, x,y, solutionSpace)
            else:
                solutionSpace[i] = []

def print_grid(grid):
    for y in range(height):
        for x in range(width):
            i = x + y * width
            print(grid[i], end = "")
        print()

def set_const(x: int, y: int, val: str, grid, solutionSpace: list[list[str]]):
    i = x + y*width
    assert val in solutionSpace[i]
    solutionSpace[i] = []
    grid[i] = val

def propagate_grid(grid, solutionSpace: list[list[str]], more: bool = False):

    singles_solutions = set((x,y, solutionSpace[x + y * width][0]) for y in range(height) for x in range(width) if len(solutionSpace[x + y * width]) == 1)
    
    neighs = []
    while len(singles_solutions) > 0:

        for x, y, v in singles_solutions:            
            set_const(x, y, v, grid, solutionSpace)
            for dx, dy in [( -1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < width and 0 <= ny < height:
                    neighs.append((nx, ny))

        singles_solutions = set()
        
        for nx, ny in neighs:
            ni = nx + ny * width
            solutionSpace[ni] = calculate_possible(grid, nx, ny)
            if len(solutionSpace[ni]) == 1:
                singles_solutions.add((nx, ny, solutionSpace[ni][0]))
        if more:
            for nx, ny in neighs:
                ni = nx + ny * width
                solutionSpace[ni] = calculate_possible2(grid, nx, ny, solutionSpace)
                if len(solutionSpace[ni]) == 1:
                    singles_solutions.add((nx, ny, solutionSpace[ni][0]))
        
    

def calculate_grid_time(grid):
    sum = 0
    for y in range(height):
        for x in range(width):
            i = x + y * width
            item = grid[i]
            if item in ['.', '#']:
                continue
            printTime = 0
            match item:
                case '|':
                    printTime = 2
                case '-':
                    printTime = 3
                case 'F':
                    printTime = 5
                case '7':
                    printTime = 7
                case 'L':
                    printTime = 11
                case 'J':
                    printTime = 13

            mult = 1 + y  + 1000 * x
            sum += printTime * mult
    return sum



def has_completed_path(grid: list[str], start) -> tuple[bool, set[str]]:
    visited = set()
    queue = [start]

    completed = True

    while len(queue) > 0:
        (x,y) = queue.pop()
        
        if (x,y) in visited:
            continue
        visited.add((x,y))
        i = x + y * width
        if grid[i] == '#':
            pass
        elif grid[i] == '.':
            completed = False
        else:
            queue += neighbours(x, y, grid[i])

    return (completed, visited)

# 0 = no loops at all, 1 == one complete loop, 2 == invalid
def is_single_path(grid: list[str]) -> int:    
    to_visit = set((x,y) for x in range(width) for y in range(height) if grid[x + y * width] not in ['.', '#'])

    loops_found = 0
    while len(to_visit) > 0:
        completed, visited = has_completed_path(grid, to_visit.pop())

        if completed:
            loops_found += 1

        if loops_found == 2:
            return 2
    

        to_visit = to_visit - visited
        pass

    return loops_found

def complete_the_grid(grid: list[str], solutionSpace: list[list[str]]) -> list[str] | None:
    if '.' not in grid:
        if is_single_path(grid) == 1:
            return grid
        else:
            None
    if not any(solutionSpace):
        return None

    if is_single_path(grid) >= 2:        
        return None
    
    nextToChooseIndex = 0
    minOptions = 100
    for i in range(len(solutionSpace)):        
        if grid[i] == '.' and len(solutionSpace[i]) < minOptions:
            minOptions = len(solutionSpace[i])
            nextToChooseIndex = i

    for i in solutionSpace[nextToChooseIndex]:
        ngrid = grid.copy()
        nSolutionSpace = [x.copy() for x in solutionSpace]
        # set_const(nextToChooseIndex % width, nextToChooseIndex // width, i, ngrid, nSolutionSpace)
        nSolutionSpace[nextToChooseIndex] = [i]
        propagate_grid(ngrid, nSolutionSpace, True)

        result = complete_the_grid(ngrid, nSolutionSpace)
        if result is not None:
            return result
        

redefine_solutionspace(grid, solutionSpace)
propagate_grid(grid, solutionSpace)

print("p1", calculate_grid_time(grid))


redefine_solutionspace2(grid, solutionSpace)
propagate_grid(grid, solutionSpace, True)

# propagate_grid(grid, solutionSpace, True)
# print_grid(grid)


print("start p2", calculate_grid_time(grid))

print_grid(grid)

import sys
sys.setrecursionlimit(width*height)
result = complete_the_grid(grid, solutionSpace)

if result is not None:
    print_grid(result)
    print("p2", calculate_grid_time(result))
else:
    print("p2 no sol found")