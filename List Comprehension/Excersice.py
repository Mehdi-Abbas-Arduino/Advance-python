# Filter only negative and zero in the list using list comprehension

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

lst = [i for i in numbers if i>0]

print(lst)

# Flatten a lst
list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

lst = [number for row in list_of_lists for number in row]

print(lst)

def flatten(lst):
    if lst == []:
        return []

    first = lst[0]

    if isinstance(first,list):
        return flatten(first) + flatten(lst[1:])
    return [first] + flatten(lst[1:])
print(flatten(list_of_lists))

# create a power modulo
lst2 = [(i, 1, *[i ** j for j in range(1,6)]) for i in range(11)]

print(lst2)


countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# output:
# [['FINLAND','FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]

l = [[countries[i][0][0].upper(),countries[i][0][0][:3],countries[i][0][1].upper()] for i in range(len(countries)) if countries[i][0][0]]
print(l)

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# output:
# [{'country': 'FINLAND', 'city': 'HELSINKI'},
# {'country': 'SWEDEN', 'city': 'STOCKHOLM'},
# {'country': 'NORWAY', 'city': 'OSLO'}]


lst = [{'country':countries[i][0][0],'city':countries[i][0][1]} for i in range(len(countries))]

print(lst)


names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
# output
# ['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']

l = [[names[i][0][0]+' '+names[i][0][1]] for i in range(len(names))]
print(l)


# Write a lambda function which can solve a slope or y-intercept of linear functions.

def slope(x1,y1,x2,y2):
    grad = lambda x1,y1,x2,y2 : (y2-y1) // (x2-x1)
    y = lambda y1,x1 : y1 - grad(x1,y1,x2,y2)*(x1)
    return grad(x1,y1,x2,y2) ,y(y1,x1)

print(slope(2,4,6,8))