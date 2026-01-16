even_numbers = list(range(2, 11, 2))
print(even_numbers)
# This code generates a list of even numbers from 2 to 10 and prints it.

squares = []
for num in range(1,11):
    square = num ** 2
    squares.append(square)
print(squares)
# This code generates a list of squares of numbers from 1 to 10 and prints it.

squares = [num ** 2 for num in range(1, 11)]
print(squares)
# This code uses a list comprehension to generate and print the same list of squares.
