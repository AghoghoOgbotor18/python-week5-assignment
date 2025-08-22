#create class
class Car:
    def move(self):          #method
        print("Driving")

class Plane:
    def move(self):          #method
        print("Flying")

class Dog:
    def move(self):          #method
        print("Running")


# Create objects
car = Car()
plane = Plane()
dog = Dog()

# Call the same method but different behavior
car.move()
plane.move()
dog.move()