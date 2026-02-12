#1
class Person:
    def greet(self):
        return "Hello"

p = Person()
print(p.greet())

#2
class Calculator:
    def add(self, a, b):
        return a + b

c = Calculator()
print(c.add(3, 4))

#3
class Dog:
    def sound(self):
        return "Bark"

d = Dog()
print(d.sound())

#4
class Counter:
    def double(self, x):
        return x * 2

c = Counter()
print(c.double(6))

#5
class Text:
    def length(self, word):
        return len(word)

t = Text()
print(t.length("Python"))
