#1
numbers = [1, 2, 3, 4, 5]
result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)

#2
nums = [10, 15, 20, 25]
result = list(filter(lambda x: x > 15, nums))
print(result)

#3
values = [-3, -1, 0, 2, 4]
result = list(filter(lambda x: x >= 0, values))
print(result)

#4
words = ["hi", "hello", "ok", "python"]
result = list(filter(lambda x: len(x) > 2, words))
print(result)

#5
nums = [3, 6, 9, 10]
result = list(filter(lambda x: x % 3 == 0, nums))
print(result)
