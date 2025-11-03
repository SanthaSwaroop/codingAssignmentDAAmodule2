def knapsack_bruteforce(values, weights, items, capacity):
    n = len(weights)
    best_value = 0
    best_items = []

    for mask in range(2 ** n):
        combo = bin(mask)[2:].zfill(n)
        total_value = 0
        total_weight = 0
        current_items = []

        for j in range(n):
            if combo[j] == '1':
                total_value += values[j]
                total_weight += weights[j]
                current_items.append(items[j])

        if total_weight <= capacity and total_value > best_value:
            best_value = total_value
            best_items = current_items.copy()

    return best_items, best_value


if __name__ == "__main__":
    items = ['A', 'B', 'C', 'D', 'E']
    weights = [1, 3, 4, 2, 5]
    values = [2, 6, 9, 5, 10]
    capacity = 9

    chosen_items, max_value = knapsack_bruteforce(values, weights, items, capacity)
    print("Best selection:", chosen_items)
    print("Maximum total value:", max_value)
