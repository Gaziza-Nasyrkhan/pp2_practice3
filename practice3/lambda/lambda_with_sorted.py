#1
numbers = [5, 2, 9, 1]
result = sorted(numbers, key=lambda x: x)
print(result)

#2
numbers = [5, 2, 9, 1]
result = sorted(numbers, key=lambda x: -x)
print(result)

#3
words = ["apple", "kiwi", "banana"]
result = sorted(words, key=lambda x: len(x))
print(result)

#4
pairs = [(1, 3), (4, 1), (2, 2)]
result = sorted(pairs, key=lambda x: x[1])
print(result)

#5
names = ["Ali", "Zara", "Bek"]
result = sorted(names, key=lambda x: x[-1])
print(result)
