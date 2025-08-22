#Answer to QUESTION 1
#define class
class Device:
    def __init__(self, brand, model):
        self.brand = brand #instance variable
        self.model = model

    def power_on(self):   #method
        print(f"{self.brand} {self.model} is powering on... 🔋")

    def power_off(self):
        print(f"{self.brand} {self.model} is shutting down... 📴")

# Inherited class
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # Call the parent constructor
        super().__init__(brand, model)
        self.os = os
        self.__storage = storage   # private attribute (encapsulation)

    def install_app(self, app):
        print(f"📲 Installing {app} on {self.brand} {self.model}...")

    def get_storage(self):
        # Encapsulation: safe way to access private storage
        return f"Remaining storage on {self.model}: {self.__storage}GB"

    # Polymorphism example: override power_on
    def power_on(self):
        print(f"{self.brand} {self.model} ({self.os}) is booting up... 🚀")


# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S23", "Android", 512)

# Use methods
phone1.power_on()
phone1.install_app("Instagram")
print(phone1.get_storage())

phone2.power_on()
phone2.power_off()





#ANSWER TO QUESTION 2
# --- Polymorphism Example ---

class Car:
    def move(self):
        print("Driving")

class Plane:
    def move(self):
        print("Flying")

class Boat:
    def move(self):
        print("Sailing")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()