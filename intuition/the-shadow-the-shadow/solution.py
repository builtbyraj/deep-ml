import math
def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)

    numerator = arrow[0]*direction[0] + arrow[1]*direction[1]
    denominator = math.sqrt(direction[0]**2 + direction[1]**2)

    return numerator/denominator
    pass
