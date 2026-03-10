number1 = [1, 2, 3, 4]
number2 = [5, 6, 7]

add = map(lambda x, y: x + y, number1, number2)
print("Addition of two lists")
print(list(add))

nums = [6, 7, 8, 9]

def sq(n):
    return n*n

square = map(sq, nums)

print("Square of numbers in list")
print(list(square)) 