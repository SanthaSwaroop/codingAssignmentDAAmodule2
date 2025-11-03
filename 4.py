def generate_permutations(nums, curr_perm, visited, all_perms):
    n = len(nums)
    if len(curr_perm) == n:
        all_perms.append(curr_perm[:])   
        return
    for i in range(n):
        if not visited[i]:
            visited[i] = True
            curr_perm.append(nums[i])
            generate_permutations(nums, curr_perm, visited, all_perms)
            curr_perm.pop()
            visited[i] = False


def travelling_salesman(distance):
    n = len(distance)
    start = 0
    cities = [i for i in range(n) if i != start]  

    all_perms = []
    visited = [False] * len(cities)

    generate_permutations(cities, [], visited, all_perms)

    min_distance = float('inf')
    min_path = None

    for order in all_perms:
        path = [start] + order + [start]
        total = 0
        for i in range(len(path) - 1):
            total += distance[path[i]][path[i + 1]]

        if total < min_distance:
            min_distance = total
            min_path = path

    print("Shortest path:", min_path)
    print("Minimum distance:", min_distance)


if __name__ == "__main__":
    distance = [
        [0, 2, 9, 10, 7],
        [1, 0, 6, 4, 3],
        [15, 7, 0, 8, 3],
        [6, 3, 12, 0, 11],
        [9, 7, 5, 6, 0]
    ]

    travelling_salesman(distance)
