items = []

# Loop to take in 5 string inputs and append them to the list
for _ in range(5):
    user_input = input()
    items.append(user_input)

# Take in the 6th input as an integer for the index
index = int(input())

# Output the whole list and the element at the specified index
print(items)
print(items[index])
