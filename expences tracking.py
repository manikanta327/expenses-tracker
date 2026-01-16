import sqlite3
from datetime import date

# Database connection
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    amount REAL,
    description TEXT
)
""")
conn.commit()


def add_expense():
    expense_date = date.today().isoformat()
    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("❌ Invalid amount")
        return

    cursor.execute(
        "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
        (expense_date, category, amount, description)
    )
    conn.commit()
    print("✅ Expense added successfully!")


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    if not rows:
        print("No expenses found.")
        return

    print("\nID | Date | Category | Amount | Description")
    print("-" * 60)
    for row in rows:
        print(row)


def update_expense():
    view_expenses()
    try:
        exp_id = int(input("\nEnter Expense ID to update: "))
        new_amount = float(input("Enter new amount: "))
    except ValueError:
        print("❌ Invalid input")
        return

    cursor.execute(
        "UPDATE expenses SET amount = ? WHERE id = ?",
        (new_amount, exp_id)
    )
    conn.commit()
    print("✅ Expense updated successfully!")


def delete_expense():
    view_expenses()
    try:
        exp_id = int(input("\nEnter Expense ID to delete: "))
    except ValueError:
        print("❌ Invalid ID")
        return

    cursor.execute("DELETE FROM expenses WHERE id = ?", (exp_id,))
    conn.commit()
    print("🗑 Expense deleted successfully!")


def total_expenses():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    print(f"\n💰 Total Expenses: {total if total else 0}")


def category_summary():
    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)
    rows = cursor.fetchall()

    print("\n📊 Category-wise Expenses")
    print("-" * 30)
    for category, total in rows:
        print(f"{category}: {total}")


def expenses_by_date():
    start = input("Enter start date (YYYY-MM-DD): ")
    end = input("Enter end date (YYYY-MM-DD): ")

    cursor.execute("""
        SELECT * FROM expenses
        WHERE date BETWEEN ? AND ?
    """, (start, end))

    rows = cursor.fetchall()
    for row in rows:
        print(row)


def menu():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Total Expenses")
        print("6. Category Summary")
        print("7. Expenses by Date")
        print("8. Exit")

        choice = input("Enter choice (1-8): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            total_expenses()
        elif choice == "6":
            category_summary()
        elif choice == "7":
            expenses_by_date()
        elif choice == "8":
            print("👋 Exiting program")
            break
        else:
            print("❌ Invalid choice")


menu()
conn.close()