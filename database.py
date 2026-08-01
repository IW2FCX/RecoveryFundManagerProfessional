from __future__ import annotations

"""SQLite database helpers for the Recovery Fund Manager."""

from pathlib import Path
import sqlite3


BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "database"
DB_DIR.mkdir(parents=True, exist_ok=True)
DB_FILE = DB_DIR / "recovery_fund_manager.sqlite3"


class Database:
    """Small SQLite wrapper used by the application."""

    def __init__(self, db_file: str | Path | None = None) -> None:
        self.db_path = Path(db_file) if db_file is not None else DB_FILE
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.create_tables()

    def create_tables(self) -> None:
        cursor = self.connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS funds (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                isin TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                bank TEXT,
                category TEXT,
                currency TEXT DEFAULT 'EUR',
                active INTEGER DEFAULT 1,
                notes TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS quotes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fund_id INTEGER NOT NULL,
                quote_date TEXT NOT NULL,
                quote_value REAL NOT NULL,
                FOREIGN KEY(fund_id) REFERENCES funds(id)
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS recovery_lots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fund_id INTEGER NOT NULL,
                sale_date TEXT,
                sale_quote REAL,
                shares REAL,
                gross_amount REAL,
                taxes REAL,
                net_amount REAL,
                recovery_target REAL,
                recovered_amount REAL DEFAULT 0,
                status TEXT DEFAULT 'OPEN',
                notes TEXT,
                FOREIGN KEY(fund_id) REFERENCES funds(id)
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS recovery_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                lot_id INTEGER,
                snapshot_date TEXT,
                quote_value REAL,
                current_value REAL,
                recovered_amount REAL,
                recovery_index REAL,
                elapsed_days INTEGER,
                FOREIGN KEY(lot_id) REFERENCES recovery_lots(id)
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS mortgage_payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                lot_id INTEGER,
                payment_number INTEGER,
                payment_date TEXT,
                amount REAL,
                paid INTEGER DEFAULT 0,
                FOREIGN KEY(lot_id) REFERENCES recovery_lots(id)
            )
            """
        )

        self.connection.commit()

    def close(self) -> None:
        self.connection.close()


def init_db() -> None:
    """Create the database file and tables if they do not exist."""
    db = Database()
    db.close()


if __name__ == "__main__":
    db = Database()
    print("Database creato correttamente.")
    print(DB_FILE)
    db.close()
