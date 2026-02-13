class Ticket:
    def __init__(self, vehicle, entry_time):
        self.vehicle = vehicle
        self.entry_time = entry_time
        self.exit_time = None
        self.fee = 0
