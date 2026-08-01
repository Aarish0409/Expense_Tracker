import mysql.connector
from mysql.connector import Error

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Aarish@123",
        database="expense_tracker"
    )

    if conn.is_connected():
        cursor = conn.cursor()
        print("Database Connected Successfully!")

except Error as e:
    print("Database Connection Failed:", e)