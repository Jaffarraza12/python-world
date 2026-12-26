mylist = []



# List with items
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, True, 3.14]  # Different types OK!

#print(fruits)


# Nested list
nested = [[1, 2, 3], ["a", "b", "c"]]
#print(nested[1][1])



#Accessing items


# Slicing(fruits[0:2])
#print(fruits[0:2])
#Changing lists
# len(my_list) (length)
#print(len(fruits))
# my_list.count(2) (count occurrences)
#print(fruits.count("apple"))
# my_list.index(2) (find position)
#print(fruits.index("banana"))




# Add items
fruits.append("grapes")
#print(fruits)
#.append("grape")      # Add to end
#.insert(1, "kiwi")


# Sorting
# numbers.sort()  
list2 = [9, 5, 4, 3, 1, 1]
list2.sort()
#print(list2)
listOrder = numbers.copy()
print(numbers)


numbers = [5, 3, 1, 4, 2]
print(sorted(numbers))
print(numbers)

# Reverse order
 # [9, 5, 4, 3, 1, 1]

# Copy
#new_list = numbers.copy()   # Create a copy