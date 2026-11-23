"""Database operation commands for managing the SQLite term library."""

import sqlite3 as sq

class db_operations:
    """Handles database initialization and schema verification."""

    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        #self.supo = support(self.db_path)

    def verify_db(self) -> None:
        with sq.connect(self.db_path) as conn:
            cur = conn.cursor()
            query = """
                CREATE TABLE IF NOT EXISTS terms (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    term TEXT,
                    def TEXT,
                    example TEXT,
                    alt_terms TEXT,
                    topic TEXT,
                    sub TEXT,
                    extra TEXT
                );
            """
            cur.execute(query)
