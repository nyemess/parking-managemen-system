class Report:
    def __init__(self, tickets, passes):
        self.tickets = tickets
        self.passes = passes

    def monthly_sales_tickets(self, month, year):
        total = 0
        for t in self.tickets:
            if t.exit_time and t.exit_time.month == month and t.exit_time.year == year:
                total += t.fee
        return total

    def monthly_vehicle_count(self, month, year):
        count = 0
        for t in self.tickets:
            if t.exit_time and t.exit_time.month == month and t.exit_time.year == year:
                count += 1
        return count

    def monthly_car_count(self, month, year):
        count = 0
        for t in self.tickets:
            if (
                t.exit_time
                and t.exit_time.month == month
                and t.exit_time.year == year
                and t.vehicle.__class__.__name__.lower() == "car"
            ):
                count += 1
        return count

    def pass_sales_by_type(self, month, year):
        result = {"weekly": 0, "monthly": 0, "single": 0}
        for p in self.passes:
            if p.purchase_date.month == month and p.purchase_date.year == year:
                t = p.get_type()
                if t in result:
                    result[t] += p.price
        return result