import numpy as np

def area_change(matrix):
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c],
    # the up arrow on [b, d]
    # return how many times areas get bigger (negative if flipped over)
    t = np.transpose(matrix)
    return np.cross(t[0], t[1])
