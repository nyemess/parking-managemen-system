from datetime import datetime
from vehicle import Car, Truck, Bike
from pricing import NormalPricing, PeakPricing, WeekendPricing
from parking_lot import ParkingLot
from finance import FinanceManager, Debtor, Creditor
from reporting import Report
from passes import WeeklyPass, MonthlyPass, SingleEntryPass

parking = ParkingLot()
finance = FinanceManager()

def safe_float(prompt):
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Please enter a valid number.")

def safe_int(prompt, min_val=None, max_val=None):
    while True:
        value = input(prompt)
        if not value.isdigit():
            print("Please enter a valid integer.")
            continue
        num = int(value)
        if min_val is not None and num < min_val:
            print(f"Value must be at least {min_val}.")
            continue
        if max_val is not None and num > max_val:
            print(f"Value must be at most {max_val}.")
            continue
        return num

while True:
    print("\n--- Urban City Parking System ---")
    print("1. Park Vehicle")
    print("2. Exit Vehicle")
    print("3. Finance")
    print("4. Reports")
    print("5. Exit")

    choice = input("Select option: ")

    if choice == "1":
        plate = input("Enter plate: ").upper()
        v_type = input("Vehicle type (car/truck/bike): ").lower()

        if v_type == "car":
            vehicle = Car(plate)
        elif v_type == "truck":
            vehicle = Truck(plate)
        elif v_type == "bike":
            vehicle = Bike(plate)
        else:
            print("Invalid vehicle type.")
            continue

        ticket = parking.park_vehicle(vehicle)
        if ticket:
            print("Vehicle parked. Available spaces:", parking.available_spaces())

    elif choice == "2":
        plate = input("Enter plate: ").upper()
        print("Pricing type: 1.Normal 2.Peak 3.Weekend")
        p = input("Choose: ")

        if p == "1":
            strategy = NormalPricing()
        elif p == "2":
            strategy = PeakPricing()
        elif p == "3":
            strategy = WeekendPricing()
        else:
            print("Invalid pricing option.")
            continue

        ticket = parking.exit_vehicle(plate, strategy)

        if ticket:
            finance.add_revenue(ticket.fee)
            print("Fee:", round(ticket.fee, 2))
            print("Available spaces:", parking.available_spaces())

    elif choice == "3":
        print("\n--- Finance Menu ---")
        print("1. Add Expense")
        print("2. Show Profit")
        print("3. Add Debtor")
        print("4. Show Overdue Debtors")
        print("5. Add Creditor")
        print("6. Show Creditors")
        print("7. Sell Pass")

        sub = input("Choose: ")

        if sub == "1":
            amount = safe_float("Expense amount: ")
            finance.add_expense(amount)
            print("Expense added.")
        elif sub == "2":
            print("Total Revenue:", finance.total_revenue())
            print("Total Expenses:", finance.total_expenses())
            print("Profit:", finance.profit())
        elif sub == "3":
            name = input("Debtor name: ")
            amount = safe_float("Amount: ")
            date_str = input("Invoice date (YYYY-MM-DD): ")
            try:
                date = datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                print("Invalid date format.")
                continue
            debtor = Debtor(name, amount, date)
            finance.add_debtor(debtor)
            print("Debtor added.")
        elif sub == "4":
            overdue = finance.overdue_debtors()
            if not overdue:
                print("No overdue debtors.")
            else:
                print("Overdue debtors (>30 days):")
                for d in overdue:
                    print(f"- {d.name}: ${d.amount}")
        elif sub == "5":
            name = input("Creditor name: ")
            amount = safe_float("Amount: ")
            creditor = Creditor(name, amount)
            finance.add_creditor(creditor)
            print("Creditor added.")
        elif sub == "6":
            creditors = finance.get_creditors()
            if not creditors:
                print("No creditors recorded.")
            else:
                print("Creditors:")
                for c in creditors:
                    print(f"- {c.name}: ${c.amount}")
        elif sub == "7":
            plate = input("Vehicle plate for pass: ").upper()
            pass_id = input("Pass ID: ")
            print("Pass type: 1.Weekly 2.Monthly 3.Single Entry")
            pt = input("Choose: ")
            purchase_date = datetime.now()

            if pt == "1":
                p_obj = WeeklyPass(pass_id, plate, purchase_date)
            elif pt == "2":
                p_obj = MonthlyPass(pass_id, plate, purchase_date)
            elif pt == "3":
                p_obj = SingleEntryPass(pass_id, plate, purchase_date)
            else:
                print("Invalid pass type.")
                continue

            finance.add_pass_sale(p_obj)
            print(f"{p_obj.get_type().title()} pass sold for ${p_obj.price}.")
        else:
            print("Invalid finance option.")

    elif choice == "4":
        month = safe_int("Enter month (1-12): ", 1, 12)
        year = safe_int("Enter year (e.g. 2026): ", 2000, 2100)

        report = Report(parking.get_history(), finance.passes_sold)

        print("\n--- Monthly Report ---")
        print("Ticket Sales:", round(report.monthly_sales_tickets(month, year), 2))
        print("Total Vehicles:", report.monthly_vehicle_count(month, year))
        print("Number of Cars:", report.monthly_car_count(month, year))

        pass_sales = report.pass_sales_by_type(month, year)
        print("Pass Sales by Type:")
        print("  Weekly:", pass_sales["weekly"])
        print("  Monthly:", pass_sales["monthly"])
        print("  Single Entry:", pass_sales["single"])

    elif choice == "5":
        print("Exiting system.")
        break

    else:
        print("Invalid option. Please choose between 1 and 5.")
