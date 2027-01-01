import math

def position_tag(position, length):
    # position: where the word is (0 = the first word)
    # length: how many words the sentence has
    # return a list of numbers (at most 16) to add to that word
    tag = []
    d = 16
    scale = 0.25
    for i in range(d // 2):
        freq = 1.0 / (10000.0 ** (2.0 * i / d))
        angle = position * freq
        tag.append(scale * math.sin(angle))
        tag.append(scale * math.cos(angle))
    return tag
