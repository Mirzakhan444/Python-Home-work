
import mysql.connector
from mysql.connector import Error


class Database:
    def __init__(self, host, user, password, database=None):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        """Connect to MySQL database."""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )

            if self.connection.is_connected():
                print("Connected to MySQL successfully!")
                return True

        except Error as e:
            print(f"Connection error: {e}")
            self.connection = None
            return False

    def get_connection(self):
        """Return the active connection."""
        return self.connection

    def execute_query(self, query, values=None):
        """Execute INSERT, UPDATE, or DELETE queries."""
        if not self.connection or not self.connection.is_connected():
            print("Database is not connected.")
            return False

        cursor = None
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, values)
            self.connection.commit()
            return True

        except Error as e:
            self.connection.rollback()
            print(f"Query error: {e}")
            return False

        finally:
            if cursor:
                cursor.close()

    def fetch_data(self, query, values=None):
        """Fetch data from database."""
        if not self.connection or not self.connection.is_connected():
            print("Database is not connected.")
            return None

        cursor = None
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, values)
            return cursor.fetchall()

        except Error as e:
            print(f"Fetch error: {e}")
            return None

        finally:
            if cursor:
                cursor.close()

    def close(self):
        """Close database connection."""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Database connection closed.")


# Example usage
if __name__ == "__main__":

    db = Database(
        host="localhost",
        user="root",
        password="your_password",
        database="test_db"
    )

    if db.connect():

        # Fetch database name
        result = db.fetch_data("SELECT DATABASE()")

        print("Current database:", result[0][0] if result else None)

        db.close()
