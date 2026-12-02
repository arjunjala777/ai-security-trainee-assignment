"""Import a practice user directory from JSONPlaceholder and display saved users."""

import argparse
import json
import sqlite3
from contextlib import closing
from urllib.error import URLError
from urllib.request import urlopen


API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_users():
    with urlopen(API_URL, timeout=10) as response:
        return json.load(response)


def validate_users(records):
    """Check the whole response before changing any stored users."""
    if not isinstance(records, list):
        raise ValueError("Expected a JSON list of users.")

    rows = []
    seen_ids = set()
    for position, user in enumerate(records, start=1):
        if not isinstance(user, dict):
            raise ValueError(f"Record {position} must be a JSON object.")
        user_id = user.get("id")
        name = user.get("name")
        email = user.get("email")
        if type(user_id) is not int or user_id < 1 or user_id in seen_ids:
            raise ValueError(f"Record {position} needs a unique positive integer ID.")
        if not all(isinstance(value, str) and value.strip() for value in (name, email)):
            raise ValueError(f"Record {position} needs a nonempty name and email.")
        seen_ids.add(user_id)
        rows.append((user_id, name.strip(), email.strip()))
    return rows


def save_users(db, rows):
    # Commit all writes together. If a write fails, roll back the import.
    with db:
        db.executemany(
            """
            INSERT INTO users (id, name, email) VALUES (?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name = excluded.name,
                email = excluded.email
            """,
            rows,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="practice_api_directory.db")
    parser.add_argument("--show-only", action="store_true",
                        help="Read saved users without contacting the API.")
    args = parser.parse_args()

    with closing(sqlite3.connect(args.db)) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL
            )
        """)
        if not args.show_only:
            rows = validate_users(fetch_users())
            save_users(db, rows)
            print(f"Imported {len(rows)} API records.")

        print("ID | Name | Email")
        for user_id, name, email in db.execute("SELECT id, name, email FROM users ORDER BY id"):
            print(f"{user_id} | {name} | {email}")


if __name__ == "__main__":
    try:
        main()
    except (URLError, OSError, ValueError, sqlite3.Error) as error:
        raise SystemExit(f"Directory error: {error}") from error
