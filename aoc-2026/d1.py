from collections import Counter
from math import prod


counter = Counter(map(int, open("./inputs/day_01.txt")))
lists = sorted(counter, key=counter.get)

print(f"p1: {prod(map(int, lists[-3:]))}")
print(f"p2: {prod(map(int, lists[:3]))}")