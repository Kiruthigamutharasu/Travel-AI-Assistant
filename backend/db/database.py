import sqlite3

DB_NAME = "travel.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # ---------------- BOOKINGS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pnr TEXT UNIQUE,
        name TEXT,
        email TEXT,
        origin TEXT,
        destination TEXT,
        date TEXT,
        mode TEXT,
        status TEXT
    )
    """)

    # ---------------- TRANSPORTS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT,
        origin TEXT,
        destination TEXT,
        price INTEGER
    )
    """)

    # ---------------- COMPLAINTS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pnr TEXT,
        email TEXT,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()

    # Insert transport data
    seed_transports()


# ==================================================
# PRE-INSERT TRANSPORT DATA (RUNS ONLY ONCE)
# ==================================================
def seed_transports():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM transports")
    count = cursor.fetchone()[0]

    if count == 0:
        sample_data = [
            ("Flight", "Chennai", "Delhi", 4500),
            ("Bus", "Chennai", "Delhi", 2500),
            ("Train", "Chennai", "Delhi", 1800),
            ("Flight", "Chennai", "Bangalore", 3000),
            ("Bus", "Chennai", "Bangalore", 800),
            ("Train", "Chennai", "Bangalore", 600),
        ]

        cursor.executemany("""
            INSERT INTO transports (type, origin, destination, price)
            VALUES (?, ?, ?, ?)
        """, sample_data)

        print("Transport data inserted")

    conn.commit()
    conn.close()