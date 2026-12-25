def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    ans = 0
    for i, j in zip(taste, movie):
        ans = ans + i * j
    return ans

def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    ans = []
    for i in movies:
        ans.append(match(taste, i))
    
    return ans
