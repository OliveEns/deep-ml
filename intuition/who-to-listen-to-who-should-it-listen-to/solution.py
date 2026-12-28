import numpy as np

def listen(query, keys):
    # query: what "it" is looking for, [animal, place]
    # keys: one row per word, what each word is, [animal, place]
    # return one share per word: how much "it" listens to it
    np.array(query)
    np.array(keys)
    scores = np.dot(keys, query)

    scores = np.exp(scores - scores.max())
    scores = scores/scores.sum()
    return scores.tolist()
