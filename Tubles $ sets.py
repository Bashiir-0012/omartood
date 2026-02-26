# 5) Tuples
coordinates = (10, 20, 30)
print(coordinates[1])
# coordinates[0] = 99  # this will cause error
print(len(coordinates))

# Sets
unique_numbers = {1, 2, 3, 3, 3, 4, 4, 5}
print(unique_numbers)

print(3 in unique_numbers)

unique_numbers.add(10)
unique_numbers.remove(2)

unique_numbers.add(5)
print(unique_numbers)
