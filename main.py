example = [1,9,5,3,7,0]

def search(inp: list, num):
    inpOrig = inp.copy()
    inp.sort()
    for i in inp:
        v = i
        if v == num:
            return True, inpOrig.index(v)
        if v > num:
            return False
    return False

def searchBinary(inp: list, num):
    inpOrig = inp.copy()
    inp.sort()
    low = 0
    high = len(inp) - 1
    mid = (low + high) // 2
    while high >= low:
        mid = (low + high) // 2
        if num > inp[mid]:
            low = mid + 1
        elif num < inp[mid]:
            high = mid - 1
        else:
            return inpOrig.index(inp[mid])
        

print(searchBinary(example, 9))