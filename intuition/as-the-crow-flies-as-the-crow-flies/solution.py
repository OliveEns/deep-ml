import math

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    ans = 0;
    for i, j in zip(a, b):
        ans = ans + (i - j)**2
    return math.sqrt(ans)
