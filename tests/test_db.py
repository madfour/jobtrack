import sqlite3
import tempfile
import unittest
from pathlib import Path

from jobtrack.db import initialize_database


class InitializeDatabaseTests(unittest.TestCase):
    def test_initialization_is_repeatable_and_creates_application_table(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "nested" / "jobtrack.sqlite3"

            initialize_database(db_path)
            initialize_database(db_path)

            with sqlite3.connect(db_path) as connection:
                row = connection.execute(
                    """
                    INSERT INTO applications (company, position, applied_on)
                    VALUES (?, ?, ?)
                    RETURNING status
                    """,
                    ("Example Co.", "Python Developer", "2026-12-18"),
                ).fetchone()

            self.assertEqual(row, ("applied",))

    def test_invalid_status_is_rejected_by_database(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = initialize_database(Path(temp_dir) / "jobtrack.sqlite3")

            with sqlite3.connect(db_path) as connection:
                with self.assertRaises(sqlite3.IntegrityError):
                    connection.execute(
                        """
                        INSERT INTO applications
                            (company, position, applied_on, status)
                        VALUES (?, ?, ?, ?)
                        """,
                        ("Example Co.", "Python Developer", "2026-12-18", "unknown"),
                    )


if __name__ == "__main__":
    unittest.main()
