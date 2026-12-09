items = []

# Loop to take in 5 string inputs and append them to the list
for _ in range(5):
    user_input = input()
    items.append(user_input)

# Take in the 6th and 7th inputs as integers for the slice indices
start_index = int(input())
end_index = int(input())

# Output the whole list and the sliced sublist
print(items)
print(items[start_index:end_index])
