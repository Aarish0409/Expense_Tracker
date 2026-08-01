from db import conn, cursor


def add_expense(user_id):
    while True:
        ex_type = input("Enter Type (Income/Expense): ").strip().lower()
        if ex_type in ("income", "expense"):
            ex_type = ex_type.capitalize()
            break
        else:
            print("Invalid type. Please enter Income or Expense.")
            continue
    while True:
        category = input("Enter category: ").strip()
        if not category:
            print("Category cannot be Empty.")
            continue
        else:
            break
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Please enter positive amount only.")
                continue
            if amount:
                break
        except ValueError:
            print("\nPlease numbers only!")
            continue

    description = input("Enter Description: ")

    cursor.execute(
        """
        INSERT INTO transactions(user_id, type, category, amount, description)
        VALUES(%s, %s, %s, %s, %s)  
        """,
        (user_id, ex_type, category, amount, description),
    )
    conn.commit()

    print("\nExpense Added Successfully!\n")


def view_expenses(user_id):
    cursor.execute(
        """
        SELECT transaction_id, type, category, amount, transaction_date
        FROM transactions
        WHERE user_id = %s
        """,
        (user_id,),
    )

    rows = cursor.fetchall()

    if rows:
        print("\n========== YOUR EXPENSES ==========\n")

        print(f"{'ID':<5}{'Type':<12}{'Category':<20}{'Amount':<12}{'Date'}")
        print("-" * 60)

        for row in rows:
            transaction_id = row[0]
            ex_type = row[1]
            category = row[2]
            amount = row[3]
            transaction_date = row[4]

            date = transaction_date.strftime("%d-%m-%Y")

            print(
                f"{transaction_id:<5}{ex_type:<12}{category:<20}₹{float(amount):<10.2f}{date}"
            )

    else:
        print("\nNo expenses found.\n")


def update_expense(user_id):
    while True:
        try:
            transaction_id = int(input("Enter Transaction ID: "))
            break
        except ValueError:
            print("Please enter numbers only.")

    cursor.execute(
        """
        SELECT * FROM transactions
        WHERE transaction_id = %s
        AND user_id = %s
        """,
        (transaction_id, user_id),
    )

    expense = cursor.fetchone()

    if not expense:
        print("No transaction found!")
        return

    print("""
        What do you want to update?

        1. Type
        2. Category
        3. Amount
        4. Description
    """)

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        while True:
            new_type = input("Enter new type (Income/Expense): ").strip().lower()

            if new_type in ("income", "expense"):
                new_type = new_type.capitalize()
                break
            else:
                print("Invalid type. Please enter Income or Expense.")

        cursor.execute(
            """
            UPDATE transactions
            SET type = %s
            WHERE transaction_id = %s
            AND user_id = %s
            """,
            (new_type, transaction_id, user_id),
        )

        conn.commit()
        print("Type updated successfully.")

    elif choice == 2:
        new_category = input("Enter new category: ").strip()

        cursor.execute(
            """
            UPDATE transactions
            SET category = %s
            WHERE transaction_id = %s
            AND user_id = %s
            """,
            (new_category, transaction_id, user_id),
        )

        conn.commit()
        print("Category updated successfully.")

    elif choice == 3:
        while True:
            try:
                new_amount = float(input("Enter new amount: "))

                if new_amount <= 0:
                    print("Please enter positive amount only.")
                    continue

                break

            except ValueError:
                print("Please numbers only.")

        cursor.execute(
            """
            UPDATE transactions
            SET amount = %s
            WHERE transaction_id = %s
            AND user_id = %s
            """,
            (new_amount, transaction_id, user_id),
        )

        conn.commit()
        print("Amount updated successfully.")

    elif choice == 4:
        new_description = input("Enter new description: ")

        cursor.execute(
            """
            UPDATE transactions
            SET description = %s
            WHERE transaction_id = %s
            AND user_id = %s
            """,
            (new_description, transaction_id, user_id),
        )

        conn.commit()
        print("Description updated successfully.")

    else:
        print("Invalid Choice!")


def delete_expense(user_id):
    while True:
        try:
            transaction_id = int(input("Enter Transaction ID: "))
            break
        except ValueError:
            print("Please enter numbers only.")

    cursor.execute(
        """
        SELECT *
        FROM transactions
        WHERE transaction_id = %s
        AND user_id = %s
        """,
        (transaction_id, user_id),
    )

    expense = cursor.fetchone()

    if not expense:
        print("No transaction found!")
        return

    else:
        print(f"""
Transaction Found:

Type: {expense[2]}
Category: {expense[3]}
Amount: ₹{float(expense[4]):.2f}
Description: {expense[5]}
""")
        while True:
            confirm = input(
                "Are you sure you want to delete this expense? (y/n): "
            ).lower()

            if confirm in ("y", "yes"):
                cursor.execute(
                    """
                    DELETE FROM transactions
                    WHERE transaction_id = %s
                    AND user_id = %s
                    """,
                    (transaction_id, user_id),
                )

                conn.commit()
                print("Transaction deleted successfully.")
                break

            elif confirm in ("n", "no"):
                print("Deletion cancelled.")
                break

            else:
                print("Please enter y or n.")
