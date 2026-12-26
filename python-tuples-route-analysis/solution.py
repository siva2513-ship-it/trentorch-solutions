from collections import Counter

def analyze_route(points: list) -> tuple:
    """
    `points` is a list of (x, y) tuples of ints, in the order
    the route visits them. Return a 5-element tuple:

      (visit_counts, bounding_box, path_length,
       net_displacement, revisit_count)

    where:
      - visit_counts: a dictionary mapping each distinct
        (x, y) tuple to how many times it appears in `points`.
      - bounding_box: a tuple ((min_x, min_y), (max_x, max_y))
        covering all points. Compute it with a loop and
        comparisons (do not use min() or max()).
      - path_length: the sum of the Manhattan distances between
        each consecutive pair of points. Use an index loop.
      - net_displacement: the Manhattan distance between the
        first and last point. Obtain the first and last points
        with extended unpacking: first, *_, last = points
        (handle a single-point route separately).
      - revisit_count: len(points) minus the number of distinct
        points, i.e. how many visits were to a point already
        seen.

    An empty `points` returns ({}, None, 0, 0, 0).
    A single point returns:
      ({point: 1}, (point, point), 0, 0, 0)

    `points` and its tuples must not be modified.
    """
    if not points:
        return ({}, None, 0, 0, 0)
    if len(points) == 1:
        point = points[0]
        return ({point: 1}, (point, point), 0, 0, 0)

    visit_points = dict(Counter(points))
    min_x = points[0][0]
    max_x = points[0][0]
    min_y = points[0][1]
    max_y = points[0][1]
    for x,y in points:
        if min_x > x:
            min_x = x
        if min_y > y:
            min_y = y
        if max_x < x:
            max_x = x
        if max_y < y:
            max_y = y
    bounding_points = ((min_x,min_y),(max_x,max_y))
    path_length = 0
    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        path_length += abs(x2 - x1) + abs(y2 - y1)
    first,*_,last = points
    net_displacement = abs(last[0]-first[0])+abs(last[1]-first[1])
    revisit_count = len(points) - len(visit_points)
    return (visit_points,bounding_points,path_length,net_displacement,revisit_count)
