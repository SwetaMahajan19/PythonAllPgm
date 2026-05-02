# Car class Blueprint for objects.
class Car:
    # Class Attribute(share all car)
    wheels=4

    # Constructor (used to create objects)
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    # Method (action)
    def display_info(self):
        print(f"{self.brand} {self.model} has {self.wheels} wheels.")    

# Creating Object.
my_car = Car("Toyota", "Corolla")
my_car.display_info()
print(my_car.brand)
print(Car.wheels)