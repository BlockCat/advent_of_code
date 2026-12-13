from ast import List
from enum import Enum
from typing import Tuple

class Operation:
    def transform(self, input: int) -> int:
        pass

class Octs(Operation):
    def transform(self, input: int) -> int:
        return int(oct(input)[2:])

class Multiply(Operation):
    def __init__(self, num: int):
        self.num = num

    def transform(self, input: int) -> int:
        return input * self.num

class Append(Operation):
    def __init__(self, num: int):
        self.num = num

    def transform(self, input: int) -> int:
        return input * 10 + self.num

class Transform(Operation):
    def __init__(self, f: int, t: int):
        self.f = f
        self.t = t

    def transform(self, input: int) -> int:        
        output = 0
        counter = 1

        if input == 0 and self.f == 0:
            return self.t

        while input > 0:
            digit = input % 10
            if digit == self.f:
                output += self.t * counter
            else:
                output += digit * counter
            counter *= 10
            input //= 10

        return output

class Division(Operation):
    def __init__(self, num: int):
        self.num = num

    def transform(self, input: int) -> int:
        return input // self.num
class Backspace(Operation):
    def transform(self, input: int) -> int:
        return input // 10

parts = set()
buttons = [Octs(), Multiply(7), Append(4), Transform(0,3), Append(9), Multiply(6), Transform(1,9), Division(3), Backspace()]


def choose(input: int, depth: int):
    if depth == 0:
        parts.add(input)
        return

    for x in buttons:
        choose(x.transform(input), depth - 1)


choose(0, 3)

print("p1: ", sum(parts))


def choose2(input: int):
    parts = set()
    queue = [input]
    while len(queue) > 0:
        input = queue.pop()
        if input > 9999:
            continue
        if input in parts:
            continue
        parts.add(input)
        for x in buttons:
            queue.append(x.transform(input))
    return parts

parts = choose2(0)

print("p2: ", sum(parts))

