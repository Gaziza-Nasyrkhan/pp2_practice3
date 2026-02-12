#1
def total(*numbers):
    print(sum(numbers))

total(1, 2, 3, 4)

#2
def minimum(*nums):
    print(min(nums))

minimum(5, 2, 9)

#3
def show_args(*items):
    print(items)

show_args("a", "b", "c")

#4
def user_info(**data):
    print(data)

user_info(name="Ali", age=20)

#5
def print_keys(**values):
    print(values.keys())

print_keys(a=1, b=2, c=3)
