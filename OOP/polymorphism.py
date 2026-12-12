class Vehicle:
    def start(self):
        print("Vehicle Starting..")


class Car:
    def start(self):
        print("Car engine is starting..")


class Bike:
    def start(self):
        print("Bike engine is starting..")

def start_vehicle(vehicle):
    vehicle.start()

vehicle1 = Vehicle()
car1 = Car()
bike1 = Bike()

start_vehicle(vehicle1)
start_vehicle(car1)
start_vehicle(bike1)