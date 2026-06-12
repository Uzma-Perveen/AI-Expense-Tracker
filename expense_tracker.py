"""
============================================================
        AI EXPENSE TRACKER - Complete Python Project
============================================================
Features:
  - Add, View, Delete Expenses
  - Category-Based Analysis
  - Search Expenses
  - File Handling (JSON)
  - AI-Based Spending Suggestions
  - Budget Limit System (Bonus)
  - Expense Sorting (Bonus)
  - Export to CSV (Bonus)
  - Colored Terminal Interface (Bonus)
============================================================
"""

import json
import csv
import os
from datetime import datetime


# ─────────────────────────────────────────────
#  COLORS (for colored terminal output - Bonus)
# ─────────────────────────────────────────────
class Color:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    CYAN    = "\033[96m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"


# ─────────────────────────────────────────────
#  FILE PATHS
# ─────────────────────────────────────────────
EXPENSES_FILE = "expenses.json"
BUDGET_FILE   = "budget.json"


# ─────────────────────────────────────────────
#  FILE HANDLING FUNCTIONS
# ─────────────────────────────────────────────

def load_expenses():
    """Load all expenses from the JSON file. Returns a list."""
    # If the file doesn't exist yet, return an empty list
    if not os.path.exists(EXPENSES_FILE):
        return []
    try:
        with open(EXPENSES_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print(Color.RED + "Warning: Could not read expenses file. Starting fresh." + Color.RESET)
        return []


def save_expenses(expenses):
    """Save the expenses list to the JSON file."""
    try:
        with open(EXPENSES_FILE, "w") as file:
            json.dump(expenses, file, indent=4)
    except IOError:
        print(Color.RED + "Error: Could not save expenses." + Color.RESET)


def load_budget():
    """Load the monthly budget from file. Returns 0 if not set."""
    if not os.path.exists(BUDGET_FILE):
        return 0
    try:
        with open(BUDGET_FILE, "r") as file:
            data = json.load(file)
            return data.get("budget", 0)
    except (json.JSONDecodeError, IOError):
        return 0


def save_budget(amount):
    """Save the monthly budget to file."""
    try:
        with open(BUDGET_FILE, "w") as file:
            json.dump({"budget": amount}, file)
    except IOError:
        print(Color.RED + "Error: Could not save budget." + Color.RESET)


# ─────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────

def print_header(title):
    """Print a formatted section header."""
    print("\n" + Color.CYAN + Color.BOLD + "=" * 50)
    print(f"   {title}")
    print("=" * 50 + Color.RESET)


def print_expense_row(index, expense):
    """Print a single expense in a readable format."""
    print(
        f"  {Color.YELLOW}[{index}]{Color.RESET} "
        f"{expense['date']:<12} "
        f"{Color.GREEN}PKR {expense['amount']:<10.2f}{Color.RESET} "
        f"{expense['category']:<15} "
        f"{expense['title']}"
    )


def get_valid_amount():
    """Keep asking until the user enters a valid positive number."""
    while True:
        try:
            amount = float(input("    Enter Amount (PKR): "))
            if amount <= 0:
                print(Color.RED + "    Amount must be greater than 0." + Color.RESET)
            else:
                return amount
        except ValueError:
            print(Color.RED + "    Invalid amount. Please enter a number." + Color.RESET)


def get_valid_date():
    """Keep asking until the user enters a date in YYYY-MM-DD format."""
    while True:
        date_str = input("    Enter Date (YYYY-MM-DD) or press Enter for today: ").strip()
        # If user presses Enter, use today's date
        if date_str == "":
            return datetime.today().strftime("%Y-%m-%d")
        try:
            datetime.strptime(date_str, "%Y-%m-%d")  # Validate format
            return date_str
        except ValueError:
            print(Color.RED + "    Invalid date format. Use YYYY-MM-DD (e.g., 2026-05-14)." + Color.RESET)


VALID_CATEGORIES = [
    "Food", "Transport", "Shopping", "Health",
    "Education", "Entertainment", "Bills", "Other"
]


def choose_category():
    """Show category menu and return the chosen category string."""
    print("\n    Categories:")
    for i, cat in enumerate(VALID_CATEGORIES, 1):
        print(f"      {i}. {cat}")
    while True:
        choice = input("    Choose category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(VALID_CATEGORIES):
            return VALID_CATEGORIES[int(choice) - 1]
        print(Color.RED + "    Invalid choice. Please enter a number from the list." + Color.RESET)


# ─────────────────────────────────────────────
#  CORE FEATURES
# ─────────────────────────────────────────────

def add_expense(expenses):
    """Feature 1: Add a new expense record."""
    print_header("ADD NEW EXPENSE")
    title    = input("    Enter Expense Title: ").strip()
    if not title:
        print(Color.RED + "    Title cannot be empty." + Color.RESET)
        return
    amount   = get_valid_amount()
    category = choose_category()
    date     = get_valid_date()

    # Create the expense as a dictionary
    expense = {
        "title":    title,
        "amount":   amount,
        "category": category,
        "date":     date
    }

    # Add to list and save
    expenses.append(expense)
    save_expenses(expenses)

    print(Color.GREEN + f"\n    ✓ Expense '{title}' of PKR {amount:.2f} added successfully!" + Color.RESET)

    # AI check: warn if budget exceeded after adding
    ai_budget_warning(expenses)


def view_expenses(expenses):
    """Feature 2: Display all stored expenses."""
    print_header("ALL EXPENSES")

    if not expenses:
        print(Color.YELLOW + "    No expenses found. Start by adding one!" + Color.RESET)
        return

    # Table header
    print(f"  {'#':<5} {'Date':<12} {'Amount':<16} {'Category':<15} {'Title'}")
    print("  " + "-" * 65)

    total = 0
    for i, expense in enumerate(expenses, 1):
        print_expense_row(i, expense)
        total += expense["amount"]

    print("  " + "-" * 65)
    print(Color.BOLD + f"  Total Expenses : PKR {total:.2f}" + Color.RESET)
    print(f"  Transactions   : {len(expenses)}")


def calculate_total(expenses):
    """Feature 3: Show total spending and transaction count."""
    print_header("TOTAL EXPENSES SUMMARY")

    if not expenses:
        print(Color.YELLOW + "    No expenses recorded yet." + Color.RESET)
        return

    total = sum(e["amount"] for e in expenses)
    count = len(expenses)

    print(f"    Total Spending   : {Color.GREEN}PKR {total:.2f}{Color.RESET}")
    print(f"    Total Transactions: {count}")

    budget = load_budget()
    if budget > 0:
        remaining = budget - total
        color = Color.GREEN if remaining >= 0 else Color.RED
        print(f"    Monthly Budget   : PKR {budget:.2f}")
        print(f"    Remaining Budget : {color}PKR {remaining:.2f}{Color.RESET}")


def category_analysis(expenses):
    """Feature 4: Show spending broken down by category."""
    print_header("CATEGORY-BASED ANALYSIS")

    if not expenses:
        print(Color.YELLOW + "    No expenses to analyze." + Color.RESET)
        return

    # Build a dictionary: category -> total amount
    category_totals = {}
    for expense in expenses:
        cat = expense["category"]
        category_totals[cat] = category_totals.get(cat, 0) + expense["amount"]

    # Find highest and lowest categories
    highest_cat = max(category_totals, key=category_totals.get)
    lowest_cat  = min(category_totals, key=category_totals.get)

    print(f"  {'Category':<20} {'Total Spent':>15}")
    print("  " + "-" * 37)

    # Sort categories by amount (highest first) - Bonus sorting feature
    for cat, total in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        bar = "█" * int(total / 100)  # Simple visual bar
        print(f"  {cat:<20} PKR {total:>10.2f}  {Color.CYAN}{bar}{Color.RESET}")

    print("  " + "-" * 37)
    print(f"\n  {Color.RED}Highest Spending: {highest_cat} (PKR {category_totals[highest_cat]:.2f}){Color.RESET}")
    print(f"  {Color.GREEN}Lowest Spending : {lowest_cat} (PKR {category_totals[lowest_cat]:.2f}){Color.RESET}")


def search_expense(expenses):
    """Feature 5: Search expenses by category, date, or title."""
    print_header("SEARCH EXPENSES")

    if not expenses:
        print(Color.YELLOW + "    No expenses to search." + Color.RESET)
        return

    print("    Search by:")
    print("      1. Title")
    print("      2. Category")
    print("      3. Date")
    choice = input("    Enter choice (1-3): ").strip()

    results = []

    if choice == "1":
        keyword = input("    Enter title keyword: ").strip().lower()
        results = [e for e in expenses if keyword in e["title"].lower()]

    elif choice == "2":
        category = choose_category()
        results = [e for e in expenses if e["category"] == category]

    elif choice == "3":
        date = input("    Enter date (YYYY-MM-DD): ").strip()
        results = [e for e in expenses if e["date"] == date]

    else:
        print(Color.RED + "    Invalid choice." + Color.RESET)
        return

    # Show results
    if not results:
        print(Color.YELLOW + "\n    No matching expenses found." + Color.RESET)
    else:
        print(f"\n  Found {len(results)} result(s):\n")
        print(f"  {'#':<5} {'Date':<12} {'Amount':<16} {'Category':<15} {'Title'}")
        print("  " + "-" * 65)
        for i, expense in enumerate(results, 1):
            print_expense_row(i, expense)


def delete_expense(expenses):
    """Feature 6: Delete an expense by its number."""
    print_header("DELETE EXPENSE")

    if not expenses:
        print(Color.YELLOW + "    No expenses to delete." + Color.RESET)
        return

    # Show all expenses first
    view_expenses(expenses)

    try:
        choice = int(input("\n    Enter the number of the expense to delete (0 to cancel): "))
        if choice == 0:
            print("    Cancelled.")
            return
        if 1 <= choice <= len(expenses):
            deleted = expenses.pop(choice - 1)     # Remove from list
            save_expenses(expenses)                 # Save updated list
            print(Color.GREEN + f"\n    ✓ Deleted: '{deleted['title']}' (PKR {deleted['amount']:.2f})" + Color.RESET)
        else:
            print(Color.RED + "    Invalid number. No expense deleted." + Color.RESET)
    except ValueError:
        print(Color.RED + "    Please enter a valid number." + Color.RESET)


# ─────────────────────────────────────────────
#  AI-BASED SUGGESTIONS (Feature 8)
# ─────────────────────────────────────────────

def ai_suggestions(expenses):
    """Show intelligent spending suggestions based on expense data."""
    print_header("AI SPENDING SUGGESTIONS")

    if not expenses:
        print(Color.YELLOW + "    Add some expenses first to get suggestions!" + Color.RESET)
        return

    total = sum(e["amount"] for e in expenses)

    # Build category totals
    category_totals = {}
    for e in expenses:
        cat = e["category"]
        category_totals[cat] = category_totals.get(cat, 0) + e["amount"]

    print(f"  {Color.BOLD}📊 Your Spending Analysis:{Color.RESET}\n")

    # Suggestion 1: Highest category warning
    if category_totals:
        top_cat   = max(category_totals, key=category_totals.get)
        top_amount = category_totals[top_cat]
        top_pct   = (top_amount / total) * 100
        print(f"  🔴 You spent {top_pct:.1f}% of your money on {Color.BOLD}{top_cat}{Color.RESET}.")
        if top_pct > 40:
            print(f"     {Color.YELLOW}Suggestion: Try to reduce {top_cat} spending below 40% of your total.{Color.RESET}")

    # Suggestion 2: Food check
    food_total = category_totals.get("Food", 0)
    if food_total > 0:
        food_pct = (food_total / total) * 100
        if food_pct > 30:
            print(f"\n  🍔 Food spending is {food_pct:.1f}% of your total.")
            print(f"     {Color.YELLOW}Suggestion: Try cooking at home more to cut food costs.{Color.RESET}")

    # Suggestion 3: Entertainment check
    ent_total = category_totals.get("Entertainment", 0)
    if ent_total > 0:
        ent_pct = (ent_total / total) * 100
        if ent_pct > 15:
            print(f"\n  🎮 Entertainment is {ent_pct:.1f}% of total expenses.")
            print(f"     {Color.YELLOW}Suggestion: Limit entertainment to under 15% of spending.{Color.RESET}")

    # Suggestion 4: Savings tip
    budget = load_budget()
    if budget > 0:
        remaining = budget - total
        if remaining > 0:
            save_target = remaining * 0.5
            print(f"\n  💰 You have PKR {remaining:.2f} left in your budget.")
            print(f"     {Color.GREEN}Suggestion: Consider saving PKR {save_target:.2f} this month.{Color.RESET}")
        else:
            overspent = abs(remaining)
            print(f"\n  ⚠️  {Color.RED}You have exceeded your budget by PKR {overspent:.2f}!{Color.RESET}")
            print(f"     Suggestion: Review your {top_cat} and Shopping expenses immediately.")

    # Suggestion 5: Frequency warning
    if len(expenses) > 20:
        print(f"\n  📈 You have {len(expenses)} transactions this period — quite frequent!")
        print(f"     {Color.YELLOW}Suggestion: Consider batching small purchases to stay aware of spending.{Color.RESET}")

    print(f"\n  {Color.GREEN}✅ Keep tracking daily to build better financial habits!{Color.RESET}")


def ai_budget_warning(expenses):
    """Quick inline warning after adding an expense (silent if no budget set)."""
    budget = load_budget()
    if budget <= 0:
        return
    total = sum(e["amount"] for e in expenses)
    usage_pct = (total / budget) * 100
    if usage_pct >= 100:
        print(Color.RED + f"  ⚠️  AI Warning: You have EXCEEDED your budget of PKR {budget:.2f}!" + Color.RESET)
    elif usage_pct >= 80:
        print(Color.YELLOW + f"  ⚠️  AI Warning: You've used {usage_pct:.1f}% of your PKR {budget:.2f} budget." + Color.RESET)


# ─────────────────────────────────────────────
#  BONUS FEATURES
# ─────────────────────────────────────────────

def set_budget():
    """Bonus: Set a monthly budget limit."""
    print_header("SET MONTHLY BUDGET")
    current = load_budget()
    if current > 0:
        print(f"    Current Budget: PKR {current:.2f}")
    try:
        amount = float(input("    Enter your monthly budget (PKR): "))
        if amount <= 0:
            print(Color.RED + "    Budget must be greater than 0." + Color.RESET)
            return
        save_budget(amount)
        print(Color.GREEN + f"    ✓ Monthly budget set to PKR {amount:.2f}" + Color.RESET)
    except ValueError:
        print(Color.RED + "    Invalid amount." + Color.RESET)


def export_to_csv(expenses):
    """Bonus: Export all expenses to a CSV file."""
    print_header("EXPORT TO CSV")

    if not expenses:
        print(Color.YELLOW + "    No expenses to export." + Color.RESET)
        return

    filename = "expenses_export.csv"
    try:
        with open(filename, "w", newline="") as csvfile:
            fieldnames = ["title", "amount", "category", "date"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(expenses)
        print(Color.GREEN + f"    ✓ Exported {len(expenses)} records to '{filename}'" + Color.RESET)
    except IOError:
        print(Color.RED + "    Error: Could not export file." + Color.RESET)


# ─────────────────────────────────────────────
#  MAIN MENU
# ─────────────────────────────────────────────

def print_menu():
    """Display the main menu."""
    print("\n" + Color.BOLD + Color.BLUE + "=" * 50)
    print("        💰 AI EXPENSE TRACKER 💰")
    print("=" * 50 + Color.RESET)
    print("  1.  Add New Expense")
    print("  2.  View All Expenses")
    print("  3.  Total Expense Summary")
    print("  4.  Category Analysis")
    print("  5.  Search Expense")
    print("  6.  Delete Expense")
    print("  7.  AI Spending Suggestions")
    print("  8.  Set Monthly Budget")
    print("  9.  Export to CSV")
    print("  0.  Exit")
    print(Color.BLUE + "=" * 50 + Color.RESET)


def main():
    """Main function — runs the menu-driven application loop."""
    print(Color.BOLD + Color.GREEN)
    print("  ╔══════════════════════════════════════╗")
    print("  ║   Welcome to AI Expense Tracker!     ║")
    print("  ║   Your Smart Financial Assistant     ║")
    print("  ╚══════════════════════════════════════╝")
    print(Color.RESET)

    # Load expenses once at startup
    expenses = load_expenses()
    print(f"  Loaded {len(expenses)} existing expense(s).")

    while True:
        print_menu()
        choice = input(Color.BOLD + "  Enter your choice: " + Color.RESET).strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            calculate_total(expenses)

        elif choice == "4":
            category_analysis(expenses)

        elif choice == "5":
            search_expense(expenses)

        elif choice == "6":
            delete_expense(expenses)

        elif choice == "7":
            ai_suggestions(expenses)

        elif choice == "8":
            set_budget()

        elif choice == "9":
            export_to_csv(expenses)

        elif choice == "0":
            print(Color.GREEN + "\n  Goodbye! Keep tracking your expenses! 👋\n" + Color.RESET)
            break

        else:
            print(Color.RED + "  Invalid choice. Please enter a number from the menu." + Color.RESET)

        input("\n  Press Enter to continue...")


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
