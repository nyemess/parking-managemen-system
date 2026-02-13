from abc import ABC, abstractmethod
from datetime import datetime, timedelta

class Pass(ABC):
    def __init__(self, pass_id, vehicle_plate, purchase_date, price):
        self.pass_id = pass_id
        self.vehicle_plate = vehicle_plate
        self.purchase_date = purchase_date
        self.price = price

    @abstractmethod
    def is_valid(self, entry_time, exit_time):
        pass

    @abstractmethod
    def get_type(self):
        pass


class WeeklyPass(Pass):
    def __init__(self, pass_id, vehicle_plate, purchase_date, price=50):
        super().__init__(pass_id, vehicle_plate, purchase_date, price)
        self.expiry_date = purchase_date + timedelta(days=7)

    def is_valid(self, entry_time, exit_time):
        return entry_time.date() <= self.expiry_date.date()

    def get_type(self):
        return "weekly"


class MonthlyPass(Pass):
    def __init__(self, pass_id, vehicle_plate, purchase_date, price=150):
        super().__init__(pass_id, vehicle_plate, purchase_date, price)
        self.expiry_date = purchase_date + timedelta(days=30)

    def is_valid(self, entry_time, exit_time):
        return entry_time.date() <= self.expiry_date.date()

    def get_type(self):
        return "monthly"


class SingleEntryPass(Pass):
    def __init__(self, pass_id, vehicle_plate, purchase_date, price=10):
        super().__init__(pass_id, vehicle_plate, purchase_date, price)
        self.used = False

    def is_valid(self, entry_time, exit_time):
        return not self.used

    def mark_used(self):
        self.used = True

    def get_type(self):
        return "single"