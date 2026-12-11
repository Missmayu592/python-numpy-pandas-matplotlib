class Animal:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def eat(self):
        return f"{self.name} is eating!"



class Cat(Animal):
    def __init__(self, name, breed):
        super().__init__(name, breed)
        self.name = name
        self.breed = breed

    def display(self):
        return f"{self.name} is a {self.breed}"


cat = Cat("Tusky", "Persian")

print(cat.display())
print(cat.eat())