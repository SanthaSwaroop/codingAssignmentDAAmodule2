def generate_permutations(nums, curr_perm, visited):
    n = len(nums)
    if len(curr_perm) == n:
        print(curr_perm)
        return
    for i in range(n):
        if not visited[i]:
            visited[i] = True
            curr_perm.append(nums[i])
            generate_permutations(nums, curr_perm, visited)

            curr_perm.pop()
            visited[i] = False

if __name__ == "__main__":
    nums = [45, 2, 3]
    visited = [False] * len(nums
    generate_permutations(nums, [], visited)
