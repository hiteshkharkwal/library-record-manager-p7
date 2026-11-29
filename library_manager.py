import json
from pathlib import Path

DATA_FILE = Path("records.json")


def load_records() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_records(records: list[dict]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)


def add_book(records: list[dict], book_id: str, title: str, author: str) -> bool:
    if any(r["id"] == book_id for r in records):
        print(f"Book ID '{book_id}' already exists.")
        return False
    records.append({
        "id": book_id.strip(),
        "title": title.strip(),
        "author": author.strip(),
        "available": True,
        "borrower": None,
    })
    save_records(records)
    return True


def list_books(records: list[dict]) -> None:
    if not records:
        print("No books in record.")
        return
    for r in records:
        status = "Available" if r["available"] else f"Issued to {r['borrower']}"
        print(f"[{r['id']}] {r['title']} by {r['author']} — {status}")


def search_books(records: list[dict], query: str) -> list[dict]:
    q = query.strip().lower()
    return [
        r for r in records
        if q in r["title"].lower() or q in r["author"].lower() or q in r["id"].lower()
    ]


def toggle_issue(records: list[dict], book_id: str, borrower: str | None = None) -> bool:
    for r in records:
        if r["id"] == book_id:
            if r["available"]:
                if not borrower:
                    print("Borrower name is required to issue a book.")
                    return False
                r["available"] = False
                r["borrower"] = borrower.strip()
            else:
                r["available"] = True
                r["borrower"] = None
            save_records(records)
            return True
    print(f"Book ID '{book_id}' not found.")
    return False


def main() -> None:
    records = load_records()
    while True:
        print("\n1. Add Book  2. List Books  3. Search  4. Issue/Return  5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_book(
                records,
                input("Book ID: "),
                input("Title: "),
                input("Author: "),
            )
        elif choice == "2":
            list_books(records)
        elif choice == "3":
            matches = search_books(records, input("Search ID/title/author: "))
            list_books(matches)
        elif choice == "4":
            book_id = input("Book ID: ").strip()
            book = next((r for r in records if r["id"] == book_id), None)
            if book and book["available"]:
                toggle_issue(records, book_id, input("Borrower name: "))
            else:
                toggle_issue(records, book_id)
        elif choice == "5":
            print("Exiting.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()