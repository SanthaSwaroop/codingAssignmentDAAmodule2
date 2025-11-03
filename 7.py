
import math

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def brute_force(points):
    min_dist = float('inf')
    pair = (None, None)
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = distance(points[i], points[j])
            if d < min_dist:
                min_dist = d
                pair = (points[i], points[j])
    return min_dist, pair

def strip_closest(strip, d_min):
    min_dist = d_min
    pair = (None, None)
    strip.sort(key=lambda p: p[1])  

    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if (strip[j][1] - strip[i][1]) >= min_dist:
                break
            d = distance(strip[i], strip[j])
            if d < min_dist:
                min_dist = d
                pair = (strip[i], strip[j])
    return min_dist, pair


def closest_pair(points):
    n = len(points)
    if n <= 3:
        return brute_force(points)

    mid = n // 2
    mid_point = points[mid]

    
    left = points[:mid]
    right = points[mid:]

    
    d_left, pair_left = closest_pair(left)
    d_right, pair_right = closest_pair(right)

    
    if d_left < d_right:
        d_min = d_left
        best_pair = pair_left
    else:
        d_min = d_right
        best_pair = pair_right

    
    strip = [p for p in points if abs(p[0] - mid_point[0]) < d_min]

    d_strip, pair_strip = strip_closest(strip, d_min)

    
    if d_strip < d_min:
        return d_strip, pair_strip
    else:
        return d_min, best_pair

if __name__ == "__main__":
    points = [(1, 2), (3, 4), (5, 1), (8, 7), (10, 10),
              (12, 3), (6, 5), (9, 2), (11, 8), (13, 6)]

    
    points.sort(key=lambda p: p[0])

    min_distance, best_pair = closest_pair(points)

    print("Closest Pair:", best_pair)
    print("Minimum Distance:", round(min_distance, 3))
