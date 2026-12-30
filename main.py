import json
from pathlib import Path

FILE = Path("books.json")
books = json.loads(FILE.read_text()) if FILE.exists() else []

def save():
    FILE.write_text(json.dumps(books, indent=2))

while True:
    print("\nLIBRARY\n1 Add book  2 Show books  3 Borrow  4 Return  5 Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        title = input("Book title: ").strip()
        books.append({"title": title, "available": True}); save()
        print("Book added.")
    elif choice == "2":
        for i, b in enumerate(books, 1):
            print(f'{i}. {b["title"]} — {"Available" if b["available"] else "Borrowed"}')
        if not books: print("No books recorded.")
    elif choice in ("3", "4"):
        title = input("Exact book title: ").strip().casefold()
        book = next((b for b in books if b["title"].casefold() == title), None)
        if not book: print("Book not found.")
        elif choice == "3" and book["available"]:
            book["available"] = False; save(); print("Borrowed.")
        elif choice == "4" and not book["available"]:
            book["available"] = True; save(); print("Returned.")
        else: print("That action is not currently possible.")
    elif choice == "5": break
    else: print("Choose 1–5.")
