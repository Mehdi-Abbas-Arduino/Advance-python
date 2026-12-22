# Flattening a list

lst = [[1,2,3],[4,5,6],[7,8,9]]

iterable = [number for row in lst for number in row]

print(iterable)


# Lambda Function

add_two_nums = lambda x,y,z : x+y+z
print(add_two_nums(1,2,3))


def power(x):
    return lambda n : x ** n

x = power(2)(3)
print(x)

