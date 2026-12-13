# Project: Expense Tracker | Installment 6
# Author: Marsha Lei Hernandez
# A simple landing page for a personal expense tracker.


def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print(f"{'EXPENSE TRACKER':^40}")
    print(f"{'Know where your money goes.':>35}")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print(f"{'[1]':>5} {'Add an expense'}")
    print(f"{'[2]':>5} {'View all expenses'}")
    print(f"{'[3]':>5} {'Show total spent'}")
    print(f"{'[4]':>5} {'Exit'}")


def print_footer(name):
    """Display the goodbye message and footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Marsha Lei Hernandez | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for expense details and add them to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(" ", size_message(amount))


def show_expenses(expenses):
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for i, expense in enumerate(expenses, start=1):
            print(f"{'':>2}{i}. {expense['item']} ({expense['category']}):\t${expense['amount']:.1f}")


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    count = len(expenses)
    subtotal = 0

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"{'':>2}{'Expenses:':<14}{count}")
    print(f"{'':>2}{'Subtotal:':<14}${subtotal:.1f}")
    print(f"{'':>2}{f'Tax ({tax_percent:.1f}%):':<14}${tax:.1f}")
    print(f"{'':>2}{'Grand total:':<14}${total:.1f}")

    if total > budget:
        print(f"{'':>2}Over budget by ${abs(left):.1f}!")
    elif total > budget * 0.9:
        print(f"{'':>2}Careful: only ${left} left.")
    else:
        print(f"{'':>2}Within budget. ${left} left.")


def main():
    """Run the expense tracker program."""
    expenses = []

    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print_footer(name)

        else:
            print(f"{'':>2}Please choose 1, 2, 3 or 4.")


main()
