def uppercase_decorator(function):

    def wrapper():
        result = function()
        return result.upper()

    return wrapper

# Two ways to do it 
def greeting():
    return "Welcome to Python"

g = uppercase_decorator(greeting)

print(g())


@uppercase_decorator
def greeting():
    return "Welcome to Python"

print(greeting())

#============================================================================================================================

# Map 

numbers = [1, 2, 3, 4, 5]

def square(x):
    return x ** 2

result = map(square, numbers)

print(list(result))

# Filter
numbers = [1, 2, 3, 4, 5]

def is_even(num):
    return num % 2 == 0

result = filter(is_even, numbers)

print(list(result))

# Reduce

from functools import reduce

numbers = [1, 2, 3, 4, 5]

def add(x, y):
    return x + y

result = reduce(add, numbers)

print(result)