grid = [x.strip() for x in open("./inputs/day_03.txt").readlines()]

height = len(grid)
width = len(grid[0])


p1_sum=0

for y in range(height):
    for x in range(width):
        if grid[y][x] == "#":
            for i in range(1, min(width-x, height-y)):
                if grid[y+i][x+i] == "#" and grid[y+i][x] == "#" and grid[y][x+i] == "#":
                    p1_sum+=1
            

print(f"p1: {p1_sum}")


p2_sum=0

for y in range(height):
    for x in range(width):
        if grid[y][x] == "#":
            for i in range(1, width-x):
                for j in range(0, height-y):
                    if x-j>=0 and y+i+j < height and grid[y+j][x+i] == "#" and grid[y+j+i][x+i-j] == "#" and grid[y+i][x-j] == "#":
                        p2_sum+=1
            

print(f"p2: {p2_sum}")


