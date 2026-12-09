n = int(input())
numbers = []

# Insert 1 at the front (index 0) of the list N times
for _ in range(n):
    numbers.insert(0, 1)

# Print the first 100 elements and the total length of the list
print(numbers[:100])
print(f"list length: {len(numbers)}")
