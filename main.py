from db import conn, cursor
from modules.auth import register, login
from modules.transaction import (
    add_expense,
    view_expenses,
    update_expense,
    delete_expense,
)
from modules.reports import show_reports


def close_database():
    cursor.close()
    conn.close()
    print("\nDatabase connection closed successfully.")
    print("Thank You!")


def print_main_menu():
    print("""
========== Expense Tracker ==========
1. Register
2. Login
3. Show All Users
4. Exit

=====================================
""")


def print_dashboard(full_name):
    print(f"""
========== DASHBOARD ==========

Welcome {full_name}

1. Add Expense
2. View Expenses
3. Update Expense
4. Delete Expense
5. Reports
6. Logout

===============================
""")


def show_all_users():
    cursor.execute("""SELECT user_id, full_name, email, created_at
                    FROM users;
                    """)
    rows = cursor.fetchall()

    if rows:
        print("\n========== ALL USERS ==========\n")

        print(f"{'ID':<5}{'Name':<25}{'Email':<35}{'Created'}")
        print("-" * 80)

        for row in rows:
            created_time = row[3].strftime("%d-%m-%Y %H:%M:%S")

            print(f"{row[0]:<5}{row[1]:<25}{row[2]:<35}{created_time}")


def main():
    while True:
        print_main_menu()
        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                register()

            elif choice == 2:
                logged_in_user = login()

                if logged_in_user:
                    user_id, full_name = logged_in_user
                    while True:
                        print_dashboard(full_name)
                        try:
                            choice2 = int(input("Enter your choice: "))
                        except ValueError:
                            print("Please enter numbers only!")
                            continue
                        if choice2 == 1:
                            add_expense(user_id)
                        elif choice2 == 2:
                            view_expenses(user_id)
                        elif choice2 == 3:
                            update_expense(user_id)
                        elif choice2 == 4:
                            delete_expense(user_id)
                        elif choice2 == 5:
                            show_reports(user_id)
                        elif choice2 == 6:
                            print("Logged out successfully.")
                            break
                        else:
                            print("Invalid choice!")

            elif choice == 3:
                show_all_users()

            elif choice == 4:
                confirm = input("Are you sure you want to exit? (y/n): ").lower()

                if confirm in ("y", "yes"):
                    close_database()
                    return

                elif confirm in ("n", "no"):
                    continue

                else:
                    print("Please enter y or n.")

            else:
                print("\nPlease enter a valid choice!")

        except ValueError:
            print("\nPlease enter numbers only!")

        except Exception as e:
            print("\nSomething went wrong:", e)


if __name__ == "__main__":
    main()
