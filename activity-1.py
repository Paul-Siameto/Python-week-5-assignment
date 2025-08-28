# Parent class
class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
        self.__mileage = 0  # encapsulated (private) attribute

    def drive(self, distance):
        """Increase mileage by given distance"""
        self.__mileage += distance
        print(f"{self.brand} drove {distance} km.")

    def get_mileage(self):
        """Getter for private mileage"""
        return self.__mileage

    def speak(self):
        """General method to be overridden"""
        return f"{self.brand} is a vehicle from {self.year}."


# Child class
class Car(Vehicle):
    def __init__(self, brand, year, model):
        # call parent constructor
        super().__init__(brand, year)
        self.model = model

    # Polymorphism: override speak method
    def speak(self):
        return f"{self.brand} {self.model} says: Vroom Vroom!"


# --- Usage ---
v1 = Vehicle("Generic Vehicle", 2010)
print(v1.speak())
v1.drive(50)
print("Mileage:", v1.get_mileage())

print("----")

c1 = Car("Toyota", 2022, "Corolla")
print(c1.speak())
c1.drive(120)
print("Mileage:", c1.get_mileage())



