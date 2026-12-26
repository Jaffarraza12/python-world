# Empty set (careful!)
empty_set = set()  # NOT {} - that's a dict!

# Set with values - both ways work
numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "orange","apple"])
print(fruits)
# From a list (removes duplicates)
scores = [85, 90, 85, 92, 90]

# Add a new score to the list
numbers.add(70)
print(numbers)

#remove from set
fruits.remove("banana")
# Convert to a set to remove duplicates
unique_names = list(set(fruits))

#print(unique_names)