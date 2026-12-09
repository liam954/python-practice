n = int(input())
numbers = []

# Append 1 to the end of the list N times
for _ in range(n):
    numbers.append(1)

# Print the first 100 elements and the total length of the list
print(numbers[:100])
print(f"list length: {len(numbers)}")
