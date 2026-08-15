"""
===========================================================
Money Lab
Database Setup Script v0.1

Purpose:
    Create the Money Lab SQLite database and the first table:
    assets.

Why this matters:
    The database will become the main storage system for Money Lab.
    CSV files will still be useful, but SQLite will be our source of truth.
===========================================================
"""

# sqlite3 lets Python work with SQLite databases.
# SQLite is built into Python, so we do not need to install anything extra.
import sqlite3

# Path to our database file.
DATABASE_PATH = "database/money_lab.db"


def create_database():
    """
    Creates the Money Lab database and required tables.
    """

    # Connect to the database.
    # If money_lab.db does not exist, SQLite creates it automatically.
    connection = sqlite3.connect(DATABASE_PATH)

    # Cursor lets us send SQL commands to the database.
    cursor = connection.cursor()

    # Create the assets table.
    # This table stores every stock and ETF Money Lab tracks.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assets (
            asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker TEXT NOT NULL UNIQUE,
            name TEXT,
            asset_type TEXT NOT NULL,
            sector TEXT,
            category TEXT
        );
    """)

    # Save changes.
    connection.commit()

    # Close the database connection.
    connection.close()

    print("Money Lab database created successfully.")
    print("Table created: assets")


if __name__ == "__main__":
    create_database()