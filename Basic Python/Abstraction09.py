from abc import ABC, abstractmethod

# Abstract class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

# Child class
class Car(Vehicle):

    def start(self):
        return "Car starts with a key"

class Bike(Vehicle):

    def start(self):
        return "Bike starts with a button"

car = Car()
bike = Bike()

print(car.start())
print(bike.start())