my_list = [2, 5, 9, 'banana', 'apple']
print(my_list)
print(len(my_list)) # Print the length of the list
my_list.append('orange') # Add 'orange' to the end of the list
print(my_list)
subset = my_list[1:4]   # Extract a subset of the list
print(subset)
new_list = my_list + ['grape', 'kiwi']  # Concatenate two lists
print(new_list)
print(new_list[2]) # Print the third element of the new list

#tuples are similar to lists, but they are immutable (cannot be changed after creation) cannot append or remove elements from a tuple.

my_tuple = (1, 2, 3, 'pear', 'peach')
print(my_tuple)
print(len(my_tuple)) # Print the length of the tuple
