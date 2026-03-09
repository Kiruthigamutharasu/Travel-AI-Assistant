import sqlite3
from database import DB_NAME

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

print("---- TRANSPORTS ----")
cursor.execute("SELECT * FROM transports")
for row in cursor.fetchall():
    print(row)

print("\n---- BOOKINGS ----")
cursor.execute("SELECT * FROM bookings")
for row in cursor.fetchall():
    print(row)

conn.close()