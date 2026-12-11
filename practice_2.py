class Animal:
    pass

class Pet(Animal):
    pass

class Dog(Pet):
    @staticmethod
    def bark():
            print("Woof woof")

a = Dog()
a.bark()