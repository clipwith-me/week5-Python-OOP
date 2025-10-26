# Polymorphism Example

class Animal:
    def move(self):
        print("Animals can move.")

class Dog(Animal):
    def move(self):
        print("Dog runs 🐕")

class Bird(Animal):
    def move(self):
        print("Bird flies 🕊️")

class Fish(Animal):
    def move(self):
        print("Fish swims 🐠")


# Demonstration
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()  # Each one behaves differently!
