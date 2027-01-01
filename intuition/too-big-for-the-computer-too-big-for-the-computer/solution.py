import numpy as np

def chances(scores):
    # scores: one number per option, can be huge or very negative
    # return one chance per option, adding up to 1
    s = np.array(scores)
    s = np.exp(s - np.max(s))
    return s / s.sum()
