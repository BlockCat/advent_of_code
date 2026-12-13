import math

s = lambda n: n*(n+1) / 2

# # (n^2 + n)/2 >= c
# # n^2 + n -2c >= 0
# d = math.sqrt(1 + 8 *(pwStart+pwLength))
# xp = (-1 + d) / 2

# steps = math.ceil(xp)

# print(steps)

def find_original(seed: str, pos: int) -> str:
    if pos < len(seed):
        return seed[pos]

    d = math.sqrt(1 + 8 * (pos+1 - len(seed)))
    bucket = math.ceil((-1 + d) / 2)

    maxSteps = bucket * (bucket + 1) // 2
    distFromSide = maxSteps + len(seed) - pos - 1


    prev = len(seed) + (bucket-1) * bucket // 2
    prev -= distFromSide * 2

    return find_original(seed, pos - prev)


seed = "cnksbfmp"
pwStart = 1315
pwLength = 16

seed = "abcde"
pwStart = 60
pwLength = 8

pw = "".join([find_original(seed, p) for p in range(pwStart-1, pwStart + pwLength-1)])
print("p1", pw)

seed = "cnksbfmp"
pwStart = 1315 + 100000000000000
pwLength = 16

# seed = "abcde"
# pwStart = 60 +100000000000000
# pwLength = 8 

pw = [find_original(seed, p) for p in range(pwStart-1, pwStart + pwLength-1)]
print("p2", "".join(pw))