from collections import Counter


distance = 0

pattern = "roygbv"
patternLength = len(pattern)


for dest in open("./inputs/day_02.txt").readline().strip():
# for dest in "vvvvvv":
    dest = dest.strip()
    for i in range(patternLength):
        distance+=1
        if dest == pattern[distance % patternLength]:
            break

print(f"p1: {distance}")

distance=0

p2line=open("./inputs/day_02.txt").readline().strip()
# p2line="groovyyoyo"

shortIndex="rvbgyo"

p2line = sorted(p2line, key=lambda x: shortIndex.index(x))

print(p2line)
for dest in p2line:
# for dest in "vvvvvv":
    dest = dest.strip()
    for i in range(patternLength):
        distance+=1
        if dest == pattern[distance % patternLength]:
            break

print(f"p2: {distance}")