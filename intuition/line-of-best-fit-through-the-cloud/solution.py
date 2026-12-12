def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best

    nume = 0
    den = 0

    for i in range(len(xs)):

        nume += xs[i]*ys[i]
        den += xs[i]**2

    return nume/den
        
    pass
