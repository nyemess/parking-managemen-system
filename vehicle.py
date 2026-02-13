from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, plate):
        self._plate = plate

    def get_plate(self):
        return self._plate

    @abstractmethod
    def get_rate(self):
        pass


class Car(Vehicle):
    def get_rate(self):
        return 5


class Truck(Vehicle):
    def get_rate(self):
        return 10


class Bike(Vehicle):
    def get_rate(self):
        return 3
