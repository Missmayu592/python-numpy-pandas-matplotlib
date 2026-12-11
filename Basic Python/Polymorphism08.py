class Dog:
    def sound(self):
        return "Dog is barks!"


class Cat:
      def sound(self):
            return "Cat is mewoing!"


class Cow:
     def sound(self):
          return "Cow is booo, moo!"

animals = [Dog(), Cat(), Cow()]

for x in animals:
     print(x.sound())
