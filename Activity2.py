s1 = {1, "Hi", 2, "Hello"}
s2 = {3, 5, False, 6.0}

s3 = zip(s1, s2)

print(list(s3))

list1 = [1, 2, 3, 4]
list2 = [6, 7, 8, 9]

for x, y in zip(list1, list2[::-1]):
    print(x, y)

stocks = ["Amazon", "Microsoft", "Google", "Facebook"]
prices = [2000, 400, 2068, 4896]

dict = {i:v for i, v in zip(stocks, prices)}
print(dict)