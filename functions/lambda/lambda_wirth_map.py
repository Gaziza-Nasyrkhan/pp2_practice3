#1
numbers = [1, 2, 3, 4]
result = list(map(lambda x: x * 2, numbers))
print(result)

#2
nums = [5, 6, 7]
result = list(map(lambda x: x ** 2, nums))
print(result)

#3
values = [10, 20, 30]
result = list(map(lambda x: x + 5, values))
print(result)

#4
words = ["a", "b", "c"]
result = list(map(lambda x: x.upper(), words))
print(result)

#5
nums = [2, 4, 6]
result = list(map(lambda x: x / 2, nums))
print(result)
