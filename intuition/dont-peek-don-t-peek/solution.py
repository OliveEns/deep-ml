import numpy as np

def listen(query, keys, position):
    # query: what the word at `position` is looking for
    # keys: one row per word of the sentence, what each word is
    # position: which word is reading (0 = the first word)
    # return one share per word, future words included
    q = np.array(query)
    k = np.array(keys)
    scores = np.dot(k, q)
    print("scores\n", scores)
    
    print("p_scores\n", scores)
    scores = np.exp(scores - scores.max())
    scores[position + 1:] = 0.0
    scores = scores/scores.sum()
    return scores.tolist()
