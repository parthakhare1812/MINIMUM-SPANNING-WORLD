import math
import random


def euclidean_distance(x1, y1, x2, y2):

    return math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )


def random_float(min_value, max_value):

    return random.uniform(
        min_value,
        max_value
    )


def clamp(value, minimum, maximum):

    return max(
        minimum,
        min(value, maximum)
    )


def percentage(value, total):

    if total == 0:
        return 0

    return (value / total) * 100


def average(values):

    if not values:
        return 0

    return sum(values) / len(values)