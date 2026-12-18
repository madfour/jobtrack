"""Database setup for JobTrack."""

import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = PROJECT_ROOT / "data" / "jobtrack.sqlite3"


def initialize_database(db_path: Path = DEFAULT_DB_PATH) -> Path:
    """Create the database file and initial schema if they do not exist."""
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                position TEXT NOT NULL,
                applied_on TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'applied'
                    CHECK (status IN (
                        'applied',
                        'interview',
                        'offer',
                        'rejected',
                        'withdrawn'
                    )),
                url TEXT,
                notes TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.execute(
            """
            CREATE INDEX IF NOT EXISTS idx_applications_status_applied_on
            ON applications (status, applied_on)
            """
        )

    return db_path
