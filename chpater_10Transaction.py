
import sqlite3

# Connect to database
conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# Create accounts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    balance REAL NOT NULL
)
""")

# Insert two sample accounts only if table is empty
cursor.execute("SELECT COUNT(*) FROM accounts")

if cursor.fetchone()[0] == 0:
    cursor.execute(
        "INSERT INTO accounts VALUES (?, ?, ?)",
        (1, "Ali", 1000)
    )

    cursor.execute(
        "INSERT INTO accounts VALUES (?, ?, ?)",
        (2, "Ahmad", 500)
    )

    conn.commit()

print("Database and table created successfully!")


# Function to display balances
def display_balances():
    cursor.execute("SELECT * FROM accounts")

    for row in cursor.fetchall():
        print(row)


# Transfer function
def transfer_money(from_id, to_id, amount):

    try:
        # Start transaction
        conn.execute("BEGIN")

        # Check sender
        cursor.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (from_id,)
        )
        sender = cursor.fetchone()

        # Check receiver
        cursor.execute(
            "SELECT id FROM accounts WHERE id = ?",
            (to_id,)
        )
        receiver = cursor.fetchone()

        if sender is None or receiver is None:
            raise ValueError("Account not found!")

        if amount <= 0:
            raise ValueError("Invalid transfer amount!")

        if sender[0] < amount:
            raise ValueError("Insufficient balance!")

        # Subtract money from sender
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, from_id)
        )

        # Add money to receiver
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, to_id)
        )

        # Save transaction
        conn.commit()

        print("\nTransfer successful!")

    except Exception as e:
        conn.rollback()
        print("\nTransaction failed:", e)
        print("Rollback completed!")


# Display balances before transfer
print("\n===== BEFORE TRANSFER =====")
display_balances()

# Transfer 200 from Ali to Ahmad
transfer_money(1, 2, 200)

# Display balances after transfer
print("\n===== AFTER TRANSFER =====")
display_balances()

# Close connection
conn.close()
