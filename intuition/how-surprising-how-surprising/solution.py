import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    ans = 0
    for i in range(len(chances)):
        if chances[i] > 0:
            ans += -chances[i] * math.log2(chances[i])

    return ans
