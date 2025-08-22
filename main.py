# Polymorphism Example in Python

# Each class has the same method name: move()
# But each class defines move() differently

class Car:
    def __init__(self, brand):
        # Attribute specific to Car
        self.brand = brand

    def move(self):
        # Car's version of move()
        print(f" {self.brand} is Driving")


class Plane:
    def __init__(self, airline):
        # Attribute specific to Plane
        self.airline = airline

    def move(self):
        # Plane's version of move()
        print(f" {self.airline} is Flying")


class Dog:
    def __init__(self, name):
        # Attribute specific to Dog
        self.name = name

    def move(self):
        # Dog's version of move()
        print(f" {self.name} is Running")


# --- Polymorphism in action ---

# We put different objects (Car, Plane, Dog) in one list
movers = [Car("Toyota"), Plane("Emirates"), Dog("Buddy")]

# Loop through them and call the SAME method name: move()
# Python automatically calls the correct version based on the object
for mover in movers:
    mover.move()