class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def sleep(self):
        return f"{self.name} is sleeping"

    def sound(self):
        return f"{self.name} makes a sounds!"


class Dog(Animal):
    def bark(self):
        return f"{self.name} says woof!"

    def sound(self):
        return "Dog barks!"

my_dog = Dog("BaaaaLi")
my_dog2 = Dog(name="maxy")

print(my_dog.bark())
print(my_dog.eat())
print(my_dog.sound())
print(my_dog2)