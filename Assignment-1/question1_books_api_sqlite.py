
import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"
DB_PATH = "books.db"


def create_table(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_key TEXT UNIQUE,
            title TEXT,
            author TEXT,
            publication_year INTEGER
        )
    """)

    conn.commit()


def fetch_books():
    """Fetch books from Open Library API."""
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    data = response.json()

    return data.get("docs", [])


def save_books(conn, books):
    """Save books into SQLite database."""
    cursor = conn.cursor()

    for book in books:
        book_key = book.get("key")

        # Skip records without a unique book key
        if not book_key:
            continue

        title = book.get("title", "Unknown Title")

        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown Author"

        years = book.get("first_publish_year")
        publication_year = years if isinstance(years, int) else None

        cursor.execute("""
            INSERT OR IGNORE INTO books
            (book_key, title, author, publication_year)
            VALUES (?, ?, ?, ?)
        """, (book_key, title, author, publication_year))

    conn.commit()


def display_books(conn):
    """Display saved books."""
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, book_key, title, author, publication_year
        FROM books
        ORDER BY id
    """)

    books = cursor.fetchall()

    print("\n========== SAVED BOOKS ==========\n")

    if not books:
        print("No books found.")
        return

    for book in books:
        print(f"ID                : {book[0]}")
        print(f"Book Key          : {book[1]}")
        print(f"Title             : {book[2]}")
        print(f"Author            : {book[3]}")
        print(f"Publication Year  : {book[4]}")
        print("-" * 40)

    print(f"\nTotal books saved: {len(books)}")


def main():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            create_table(conn)

            print("Fetching books from Open Library API...")

            books = fetch_books()

            print(f"Fetched {len(books)} books successfully.")

            save_books(conn, books)

            display_books(conn)

            print("\nProgram completed successfully.")

    except requests.RequestException as exc:
        print(f"API error: {exc}")

    except sqlite3.Error as exc:
        print(f"Database error: {exc}")

    except ValueError as exc:
        print(f"Data error: {exc}")


if __name__ == "__main__":
    main()
