def generate_combinations(elements, start_index, current_combination, k, all_combinations):
    if len(current_combination) == k:
        all_combinations.append(current_combination.copy())
        return
    
    for i in range(start_index, len(elements)):
        current_combination.append(elements[i])
        generate_combinations(elements, i + 1, current_combination, k, all_combinations)
        current_combination.pop()


def knapsack_bruteforce(weights, values, capacity):
    n = len(weights)
    best_value = 0
    best_weight = 0
    best_items = []

    for r in range(1, n + 1):
        all_combos = []
        generate_combinations(list(range(n)), 0, [], r, all_combos)
        
        for combo in all_combos:
            total_weight = sum(weights[i] for i in combo)
            total_value = sum(values[i] for i in combo)

            if total_weight <= capacity and total_value > best_value:
                best_value = total_value
                best_weight = total_weight
                best_items = combo

    return best_items, best_weight, best_value


if __name__ == "__main__":
    weights = [3, 4, 2, 5, 1, 6]   # Weight of each item
    values  = [6, 8, 4, 10, 2, 12] # Value of each item
    capacity = 10                   # Bag capacity

    items, total_weight, total_value = knapsack_bruteforce(weights, values, capacity)

    p
