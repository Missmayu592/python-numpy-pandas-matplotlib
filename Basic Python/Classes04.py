class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):
        print("Bark!!")

Jerry = Dog(name="Jerry", breed="Labrador")
Jerry.breed
Jerry.bark()