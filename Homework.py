limit = int(input("Enter number: "))
odd = [ num for num in range(limit) if num % 2 != 0]
print(odd)

fruit = ["apple", "banana", "cherry", "strawberry"]
capital = [fruit.capitalize() for fruit in fruit]
print(capital)