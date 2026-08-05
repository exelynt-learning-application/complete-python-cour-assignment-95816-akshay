# Number Pyramid & Analysis Program

rows = 5
total_numbers = 0
total_sum = 0

print("Number Pyramid:\n")

for i in range(1, rows + 1):
    for j in range(1, i + 1):

        # Skip number 3
        if j == 3:
            continue

        print(j, end=" ")

        total_numbers += 1
        total_sum += j

        # Stop printing if number reaches 5
        if j == 5:
            break

    print()

print("\nAnalysis")
print("Total Numbers Printed:", total_numbers)
print("Sum of Numbers:", total_sum)
