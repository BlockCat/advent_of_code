import heapq

input = list(map(lambda line: line[6:].strip().split(" "), open("./inputs/day_11.txt").readlines()))
# input = list(map(lambda line: line[6:].strip().split(" "), open("./inputs/day_11 copy.txt").readlines()))

def find_number(acc: int) -> int:

    for line in input:
        oa = acc
        match line:
            case ("acc", "+", n):
                acc = acc + int(n)
            case (n, "-", "acc"):
                acc = int(n) - acc
            case ("acc", "+", n, "if", "acc", "<", y):
                if acc < int(y):
                    acc = acc + int(n)
            case ("acc", "+", n, "if", "acc", ">", y):
                if acc > int(y):
                    acc = acc + int(n)
            case (n, "-", "acc", "if", "acc", "<", y):
                if acc < int(y):
                    acc = int(n) - acc
            case (n, "-", "acc", "if", "acc", ">", y):
                if acc > int(y):
                    acc = int(n) - acc    
        
    return acc    

print("p1", find_number(2026))

buckets = [(None, None, 1)]

# < n
def split_bucket_lt(bucket: tuple[int | None, int | None, int], n: int) -> list[tuple[int | None, int | None, int]]: 
    l = bucket[0]
    r = bucket[1]
    return [(bucket[0], n-1, bucket[2]), (n, bucket[1], bucket[2])]
# > n
def split_bucket_gt(bucket: tuple[int | None, int | None, int], n: int) -> list[tuple[int | None, int | None, int]]:    
    l = bucket[0]
    r = bucket[1]
    return [(bucket[0], n, bucket[2]), (n+1, bucket[1], bucket[2])] 

def shift(bucket: tuple[int | None, int | None, int], n: int) -> tuple[int | None, int | None, int]:
    l = bucket[0]+n if bucket[0] is not None else None
    r =  bucket[1]+n if bucket[1] is not None else None
    return (l, r, bucket[2])

def invers(bucket: tuple[int | None, int | None, int], n: int) -> tuple[int | None, int | None, int]:
    l = (n - bucket[1]) if bucket[1] is not None else None
    r = (n - bucket[0]) if bucket[0] is not None else None
    return (l, r, bucket[2])

def is_bucket_left_of(bucket, y: int) -> bool:
    return bucket[1] is not None and bucket[1] < y
def is_bucket_right_of(bucket, y: int) -> bool:
    return bucket[0] is not None and bucket[0] > y

def recombine_bucket_list(list: list[tuple[int, int, int]]) -> list[tuple[int, int, bool]]:
    leftMost = None
    rightMost = None

    if len(list) == 0:
        return []
    for l, r, _ in list:
        
        if l is not None:
            leftMost = min(l, leftMost) if leftMost is not None else l
            rightMost = max(l, rightMost) if rightMost is not None else l
        if r is not None:
            leftMost = min(r, leftMost) if leftMost is not None else r
            rightMost = max(r, rightMost) if rightMost is not None else r

    if leftMost is None and rightMost is None:
        leftMost = -10000
        rightMost = 10000
    

    events = []
    
    leftMost -= 10
    rightMost += 10
    for l, r, e in list:
        heapq.heappush(events, (l if l is not None else leftMost, e))
        heapq.heappush(events, (r+1 if r is not None else rightMost, -e))

    nb = []
    summed = 0
    lastVal = leftMost

    # print("e", events)
    while events:
        p, e = heapq.heappop(events)
        if p == lastVal:
            summed += e
        else:        
            if p == rightMost:                
                nb.append((lastVal if lastVal is not leftMost else None, None, summed))
            else:
                nb.append((lastVal if lastVal is not leftMost else None, p-1, summed))
            summed += e            
        lastVal = p

    # print(lastVal, "=", leftMost, rightMost)
    # assert lastVal == rightMost

    # print("ob", list)
    # print("nb", nb)


    return nb

    

def create_bucket_list(line: list[str], buckets) -> list[tuple[int, int, int]]:
    match line:
        case ("acc", "+", n):
            n = int(n)
            return [shift(b, n) for b in buckets]
        case (n, "-", "acc"):
            n = int(n)
            return [invers(b, n) for b in buckets]
        case ("acc", "+", n, "if", "acc", "<", y):
            n = int(n)
            y = int(y)
            
            next_bucket = []
            for b in buckets:
                left = is_bucket_left_of(b,y)
                right = is_bucket_right_of(b,y-1)
                if left and right:
                    raise Exception("both completely to the left and right")
                elif left:
                    next_bucket.append(shift(b, n))
                elif right:
                    next_bucket.append(b)
                else:
                    sp = split_bucket_lt(b, y)
                    next_bucket.append(shift(sp[0], n))
                    next_bucket.append(sp[1])
                
            return next_bucket
        case ("acc", "+", n, "if", "acc", ">", y):
            n = int(n)
            y = int(y)
            next_bucket = []
            for b in buckets:
                
                left = is_bucket_left_of(b,y+1)
                right = is_bucket_right_of(b,y)

                if left and right:
                    raise Exception("both completely to the left and right")
                elif left:
                    next_bucket.append(b)
                elif right:
                    next_bucket.append(shift(b, n))
                else:
                    sp = split_bucket_gt(b, y)
                    next_bucket.append(sp[0])
                    next_bucket.append(shift(sp[1],n))
            return next_bucket
        case (n, "-", "acc", "if", "acc", "<", y):
            n = int(n)
            y = int(y)
            

            next_bucket = []
            for b in buckets:
                left = is_bucket_left_of(b,y)
                right = is_bucket_right_of(b,y-1)
                if left and right:
                    raise Exception("both completely to the left and right")
                elif left:
                    next_bucket.append(invers(b, n))
                elif right:
                    next_bucket.append(b)
                else:
                    sp = split_bucket_lt(b, y)
                    next_bucket.append(invers(sp[0], n))
                    next_bucket.append(sp[1])
                
            return next_bucket
            
        case (n, "-", "acc", "if", "acc", ">", y):
            n = int(n)
            y = int(y)

            next_bucket = []
            for b in buckets:
                
                left = is_bucket_left_of(b,y+1)
                right = is_bucket_right_of(b,y)

                if left and right:
                    raise Exception("both completely to the left and right")
                elif left:
                    next_bucket.append(b)
                elif right:
                    next_bucket.append(invers(b, n))
                else:
                    sp = split_bucket_gt(b, y)
                    next_bucket.append(sp[0])
                    next_bucket.append(invers(sp[1],n))
            return next_bucket

for line in input:
    buckets = recombine_bucket_list(create_bucket_list(line, buckets))
    # assert(all((le <= ri for le, ri, _ in buckets if le is not None and ri is not None)))
    # print(line, buckets)

def bucket_contains(b, v: int) -> bool:
    l = b[0] if b[0] is not None else v - 100
    r = b[1] if b[1] is not None else v + 100

    if v < l:
        return False
    if r < v:
        return False
    return True
    
for b in buckets:
    if bucket_contains(b, 2026):
        print("p2", b[2])
