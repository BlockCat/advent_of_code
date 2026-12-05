


from collections import Counter


def instruct(line: str, size: int) -> str | None:
    subsets = [line[0:size]]
    lineSize = len(line)
    for chak in range(1, (lineSize/size).__ceil__()):
        ss = line[size*chak:size*(chak+1)]
        if len(ss) < size:
            ss = ss + "?"*(size-len(ss))
        subsets.append(ss)

    instruction = ""
    for i in range(size):
        charsAtPos = set(s[i] for s in subsets)
        # print(charsAtPos)
        if len(charsAtPos) > 2:
            return None
        if (len(charsAtPos) == 2 and "?" not in charsAtPos):
            return None
        if "?" in charsAtPos:
            charsAtPos.remove("?")

        if len(charsAtPos) > 0:    
            instruction += charsAtPos.pop()
        else:
            instruction += "?"        
    return instruction

def instructions(line:str) -> str:
    c = Counter(line)    
    lineSize = len(line)
    if c.get("?") == lineSize:
        return "r"

    for size in range(1, lineSize+1):
        result = instruct(line, size)
        if result != None:
            return result

    print("none found?!?!", line)


input = [x.strip() for x in open("./inputs/day_04.txt").readlines()]
inputFlat = "".join(input).strip()

instructionSizes = [len(instructions(x.strip())) for x in input]


print(f"p1: {sum(instructionSizes)}")
print(f"p2: {len(instructions(inputFlat))}")