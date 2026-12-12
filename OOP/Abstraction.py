# from abc import ABC,abstractmethod


# class Animal(ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass

# class Dog(Animal):
#     def make_sound(self):
#         print("Dog barks")

# dog = Dog()
# dog.make_sound()

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

rec = Rectangle(5, 10)

print("Area of Rectangle:", rec.calculate_area())