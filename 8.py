
print("Enter elements of Matrix A (2x2):")
A = []
for i in range(2):
    row = []
    for j in range(2):
        val = int(input(f"Enter A[{i+1}][{j+1}]: "))
        row.append(val)
    A.append(row)

print("\nEnter elements of Matrix B (2x2):")
B = []
for i in range(2):
    row = []
    for j in range(2):
        val = int(input(f"Enter B[{i+1}][{j+1}]: "))
        row.append(val)
    B.append(row)

C = [[0, 0],
     [0, 0]]

for i in range(2):
    for j in range(2):
        for k in range(2):
            C[i][j] += A[i][k] * B[k][j]


print("\nResultant Matrix (A x B):")
for i in range(2):
    for j in range(2):
        print(C[i][j], end=" ")
    print()
