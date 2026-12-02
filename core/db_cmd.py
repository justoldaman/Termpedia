# Database operation commands for managing the SQLite term library.

import sqlite3 as sq
from contextlib import closing


class db_operations:
    """Handles database operations and schema verification."""

    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        self.verify_db()

    def verify_db(self) -> None:
        """Verify that the db exists and there is a table to store terms."""
        query = """
            CREATE TABLE IF NOT EXISTS terms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                term TEXT NOT NULL,
                def TEXT,
                example TEXT,
                alt_terms TEXT,
                topic TEXT,
                sub TEXT,
                extra TEXT
            );
        """
        with closing(sq.connect(self.db_path)) as conn:
            with conn:
                conn.execute(query)

    def add_term(
        self,
        term: str,
        definition: str,
        example: str = "",
        alt_terms: str = "",
        topic: str = "",
        sub: str = "",
        extra: str = ""
    ) -> int | None:
        """
        Insert a new term into the database.

        Args:
            term: The primary term or word.
            definition: The meaning of the term.
            example: An example sentence or usage (optional).
            alt_terms: Synonyms or alternative spellings (optional).
            topic: Main category/topic (optional).
            sub: Subcategory (optional).
            extra: Any additional notes (optional).

        Returns:
            The row ID of the newly inserted term.
        """
        query = """
            INSERT INTO terms (term, def, example, alt_terms, topic, sub, extra)
            VALUES (?, ?, ?, ?, ?, ?, ?);
        """
        params = (term, definition, example, alt_terms, topic, sub, extra)

        with closing(sq.connect(self.db_path)) as conn:
            with conn:
                cur = conn.cursor()
                cur.execute(query, params)
                return cur.lastrowid

    def search_term(
        self,
        ser: str | int,
        by_id: bool = False,
        by_sub: bool = False,
        by_topic: bool = False
    ) -> list[dict]:
        """
        Search for data inside the db.
        By DEFAULT, search is done by term (and alt_terms). If a flag is True,
        search is done by that specific column.

        Args:
            ser: Data by which search is done.
            by_id: Search by exact entry ID.
            by_sub: Search by subject/subcategory.
            by_topic: Search by topic name.

        Returns:
            Matching rows as a list of dictionaries.
        """
        if by_id:
            query = "SELECT * FROM terms WHERE id = ?;"
            params = (ser,)
        elif by_sub:
            query = "SELECT * FROM terms WHERE sub LIKE ?;"
            params = (f"%{ser}%",)
        elif by_topic:
            query = "SELECT * FROM terms WHERE topic LIKE ?;"
            params = (f"%{ser}%",)
        else:
            # Default: search in both 'term' and 'alt_terms'
            query = "SELECT * FROM terms WHERE term LIKE ?;"
            params = (f"%{ser}%",)

        with closing(sq.connect(self.db_path)) as conn:
            conn.row_factory = sq.Row
            cur = conn.cursor()
            cur.execute(query, params)
            return [dict(row) for row in cur.fetchall()]
