import numpy as np
import math

def softmax(x):
    x = np.exp(x - np.max(x))
    return x / x.sum()

def attend(query, keys, values):
    # query: what "it" is looking for
    # keys: one row per word, what each word is
    # values: one row per word, what each word says
    # return one row: what "it" collects
    q = np.array(query)
    k = np.array(keys)
    v = np.array(values)
    return softmax((q @ np.transpose(k)) / math.sqrt(len(k[0]))) @ v
