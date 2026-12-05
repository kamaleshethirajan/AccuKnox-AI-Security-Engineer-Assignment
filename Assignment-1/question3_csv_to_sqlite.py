
import csv
import sqlite3

CSV_FILE = "users_sample.csv"
DB_FILE = "users.db"


def create_table(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    conn.commit()


def import_csv(conn, filename):
    cursor = conn.cursor()

    imported = 0
    duplicates = 0
    invalid = 0

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip()

            if not name or not email or "@" not in email:
                invalid += 1
                continue

            try:
                cursor.execute(
                    "INSERT INTO users (name, email) VALUES (?, ?)",
                    (name, email)
                )

                imported += 1

            except sqlite3.IntegrityError:
                duplicates += 1

    conn.commit()

    print("\nImport Summary")
    print(f"Imported records: {imported}")
    print(f"Duplicate records: {duplicates}")
    print(f"Invalid records: {invalid}")


def main():
    try:
        with sqlite3.connect(DB_FILE) as conn:
            create_table(conn)

            import_csv(conn, CSV_FILE)

            cursor = conn.cursor()

            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()

            print("\nUser Records")

            for user in users:
                print(
                    f"ID: {user[0]}, "
                    f"Name: {user[1]}, "
                    f"Email: {user[2]}"
                )

            print(f"\nTotal users: {len(users)}")
            print("\nProgram completed successfully.")

    except FileNotFoundError:
        print(f"CSV file not found: {CSV_FILE}")

    except sqlite3.Error as exc:
        print(f"Database error: {exc}")


if __name__ == "__main__":
    main()
