from abc import ABC, abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass

class car(vehicle):
    def start(self):
       print("car is starting")
    def stop(self):
        print("car is stopping")

class bike(vehicle):
    def start(self):
       print("bike is starting")
    def stop(self):
        print("bike is stopping")

def drive_vehicle(vehicle):
    vehicle.start()
    # ... perform actions
    vehicle.stop()

my_car = car()
my_bike = bike()

drive_vehicle(my_car)
drive_vehicle(my_bike)
