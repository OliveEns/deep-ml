import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    scores = np.asarray(scores, dtype=float)
    result = np.exp(scores - scores.max())
    result = result / result.sum()
    return result.tolist()
