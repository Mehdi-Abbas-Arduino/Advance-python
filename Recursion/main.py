# def sum_to_n(n):
#     if n <= 0:
#         return 0
#     return n + sum_to_n(n - 1)

# print(sum_to_n(3))


# def fast_power(base, exp):
#     if exp == 0:
#         return 1
#     half = fast_power(base, exp // 2)
#     if exp % 2 == 0:
#         return half * half
#     return base * half * half


# print(fast_power(2,5))

'''
fast_power(2, 0) = 1

fast_power(2, 1)
half = 1
return 2 * 1 * 1 = 2

fast_power(2, 2)
half = 2
return 2 * 2 = 4

fast_power(2, 5)
half = 4
return 2 * 4 * 4 = 32

'''

def digit_sum(n):
    if n == 0: 
        return 0
    return (n % 10) + digit_sum(n // 10)

print(digit_sum(111))

def count_digits(n):
    if n < 10: 
        return 1
    return 1 + count_digits(n // 10)

x = "11111111111111111"
print(len(x))
print(count_digits(11111111111111111))

def reverse_num(n, acc=0):
    if n == 0: 
        return acc
    return reverse_num(n // 10, acc * 10 + (n % 10))


print(reverse_num(356))

def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print(gcd(2,6))


# def is_num_palindrome(n):
#     return n >= 0 and n == reverse_num(n)


# print(is_num_palindrome(121))

# def palindorme(n,value=0,acc=None):
#     if n == 0 :
#         if acc == value:
#             return True 
#         else:
#             return False
#     if acc is None :
#         acc = n

#     v = n % 10
#     value = (value * 10) + v
#     n = n // 10 
#     return palindorme(n,value,acc)

# print(palindorme(121))

def reverse_str(s):
    if len(s) <= 1: 
        return s
    return reverse_str(s[1:]) + s[0] 

print(reverse_str("Mehdi"))
def min_max(vals):
    if len(vals) == 1:
        return vals[0], vals[0]
    small, large = min_max(vals[1:])
    return min(vals[0], small), max(vals[0], large)

print(min_max([2,4,6,8,4]))


def flatten(lst):
    if not lst:
        return []

    first = lst[0]

    if isinstance(first, list):
        return flatten(first) + flatten(lst[1:])

    return [first] + flatten(lst[1:])

print(flatten([1,[2,3,[4]]]))