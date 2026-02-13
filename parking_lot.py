from datetime import datetime
from ticket import Ticket

class ParkingLot:
    def __init__(self, total_spaces=300):
        self._total_spaces = total_spaces
        self._active_tickets = {}
        self._history = []

    def available_spaces(self):
        return self._total_spaces - len(self._active_tickets)

    def park_vehicle(self, vehicle):
        if self.available_spaces() <= 0:
            print("Parking full.")
            return None

        if vehicle.get_plate() in self._active_tickets:
            print("Vehicle already parked.")
            return None

        ticket = Ticket(vehicle, datetime.now())
        self._active_tickets[vehicle.get_plate()] = ticket
        return ticket

    def exit_vehicle(self, plate, pricing_strategy):
        ticket = self._active_tickets.get(plate)

        if not ticket:
            print("Vehicle not found.")
            return None

        ticket.exit_time = datetime.now()
        duration = (ticket.exit_time - ticket.entry_time).seconds / 3600
        rate = ticket.vehicle.get_rate()

        ticket.fee = pricing_strategy.calculate_fee(duration, rate)

        self._history.append(ticket)
        del self._active_tickets[plate]

        return ticket

    def get_history(self):
        return self._history
