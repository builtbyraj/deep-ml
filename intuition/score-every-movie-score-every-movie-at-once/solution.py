def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    n = len(movies)

    m = len(taste)

    scores = []
    score = 0

    for i in range(n):
        score = 0
        for j in range(m):
            score += taste[j]*movies[i][j]
        scores.append(score)

    return scores

    pass
