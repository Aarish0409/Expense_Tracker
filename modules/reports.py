from db import cursor


def get_total(user_id, transaction_type):
    cursor.execute(
        """
        SELECT SUM(amount)
        FROM transactions
        WHERE user_id = %s
        AND type = %s
        """,
        (user_id, transaction_type),
    )

    result = cursor.fetchone()

    if result[0] is None:
        return 0

    return result[0]


def show_reports(user_id):
    while True:
        print("""
          ========== REPORTS ==========

            1. Total Income
            2. Total Expense
            3. Current Balance
            4. Category-wise Expenses
            5. Back""")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter numbers only.")
            continue
        if choice == 1:
            income = get_total(user_id, "income")
            print(f"Total Income: ₹{float(income):.2f}")

        elif choice == 2:
            expense = get_total(user_id, "expense")
            print(f"Total Expense: ₹{float(expense):.2f}")

        elif choice == 3:
            income = get_total(user_id, "income")
            expense = get_total(user_id, "expense")
            balance = income - expense
            print(f"Current Balance: ₹{float(balance):.2f}")

        elif choice == 4:
            cursor.execute(
                """
                           SELECT category, SUM(amount)
                            FROM transactions
                            WHERE user_id = %s
                            AND type = %s
                            GROUP BY category
                           """,
                (user_id, "expense"),
            )
            rows = cursor.fetchall()
            if rows:
                print("\n========== CATEGORY WISE EXPENSES ==========\n")
                print(f"{'Category':<20}{'Amount':>15}")
                print("-" * 35)

                for row in rows:
                    category = row[0]
                    amount = row[1]
                    print(f"{category:<20}₹{float(amount):>10.2f}")
            else:
                print("No expenses found.")
        elif choice == 5:
            break
