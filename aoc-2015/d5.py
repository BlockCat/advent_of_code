
text = open('./input/d05.txt', "r")
text = text.readlines()

vowels = ["a","e","i", "o","u"]
blacklist = ["ab","cd","pq","xy"]
doubles = [chr(x) + chr(x) for x in range(ord('a'), ord('z') + 1)]

def is_nice(line: str) -> bool: 
    line = line.strip()
    
    vowels = sum([line.count(x) for x in vowels])
    blacks = sum([line.count(x) for x in blacklist])
    doubles = sum([line.count(x) for x in doubles])
    if vowels < 3:
        return False
    if blacks > 0:
        return False
    if doubles == 0:
        return False
    return True

nices = [nice for nice in text if is_nice(nice)]

print(len(nices))

