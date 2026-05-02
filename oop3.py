class Car:
    wheels = 4

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"{self.brand} {self.model} has {self.wheels} wheels.")


# Create object
car1 = Car("Toyota", "Camry")

# Call method
car1.display_info()

