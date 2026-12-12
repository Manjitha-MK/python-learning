class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def display_info(self):
        print("brand:",self.brand)
        print("year:",self.year)

class Car(Vehicle):
    def __init__(self, brand, year,fuel_type):
        super().__init__(brand, year)
        self.fuel_type = fuel_type

    def display_car_info(self):
        self.display_info()
        print("fuel type:",self.fuel_type)

car1 = Car("Toyota", 2024, "Petrol")
car2 = Car("Honda", 2025, "Diesel")
car1.display_car_info()
print()
car2.display_car_info()