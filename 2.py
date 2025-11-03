def generate_combinations(elements, start_index, current_combinations, k):
    if len(current_combinations) == k:
        print("Combination:", current_combinations)
        return
    
    for i in range(start_index, len(elements)):
        current_combinations.append(elements[i])
        generate_combinations(elements, i + 1, current_combinations, k)
        current_combinations.pop()  


if __name__ == "__main__":
    elements = ['A', 'B', 'C', 'D']
    k = 2
    print(f"All combinations of size {k}:")
    generate_combinations(elements, 0, [], k)
