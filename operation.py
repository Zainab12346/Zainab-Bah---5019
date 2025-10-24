# operations.py
"""
Library operations module.

"""

# Global data storage
books = {}
members = []
GENRES = ("Fiction", "Non-Fiction", "Sci-Fi", "Mystery", "Romance", "Fantasy")


# Helper functions
def find_member(member_id):
    """Return member dict for member_id or None if not found."""
    for m in members:
        if m.get("member_id") == member_id:
            return m
    return None


def book_exists(isbn):
    """Return True if isbn exists in books, False otherwise."""
    return isbn in books


# Create
def add_book(isbn, title, author, genre, total_copies):
    if not isinstance(isbn, str) or isbn == "":
        return False
    if book_exists(isbn):
        return False
    if genre not in GENRES:
        return False
    try:
        total = int(total_copies)
        if total < 0:
            return False
    except (TypeError, ValueError):
        return False
    books[isbn] = {
        "title": str(title),
        "author": str(author),
        "genre": genre,
        "total_copies": total,
        "available_copies": total,
    }
    return True

# Adding new member
def add_member(member_id, name, email):
    if not isinstance(member_id, str) or member_id == "":
        return False
    if find_member(member_id):
        return False
    members.append({
        "member_id": member_id,
        "name": str(name),
        "email": str(email),
        "borrowed_books": []
    })
    return True


# Read
def search_books(query, by="title"):
    q = str(query).lower()
    results = []
    for isbn, info in books.items():
        if by == "author":
            field = info.get("author", "")
        else:
            field = info.get("title", "")
        if q in field.lower():
            # return a copy with isbn included for clarity
            entry = info.copy()
            entry["isbn"] = isbn
            results.append(entry)
    return results


# Update specified fields of book if it exists and genre valid.
def update_book(isbn, title=None, author=None, genre=None, total_copies=None):
    if not book_exists(isbn):
        return False
    book = books[isbn]
    if genre is not None and genre not in GENRES:
        return False
    if title is not None:
        book["title"] = str(title)
    if author is not None:
        book["author"] = str(author)
    if genre is not None:
        book["genre"] = genre
    if total_copies is not None:
        try:
            new_total = int(total_copies)
            if new_total < 0:
                return False
        except (TypeError, ValueError):
            return False
        delta = new_total - book["total_copies"]
        book["total_copies"] = new_total
        book["available_copies"] += delta
        if book["available_copies"] < 0:
            # cannot have negative available copies; rollback and fail
            book["available_copies"] -= delta
            book["total_copies"] -= delta
            return False
        if book["available_copies"] > book["total_copies"]:
            book["available_copies"] = book["total_copies"]
    return True

#Update member fields if member exists
def update_member(member_id, name=None, email=None):
    member = find_member(member_id)
    if not member:
        return False
    if name is not None:
        member["name"] = str(name)
    if email is not None:
        member["email"] = str(email)
    return True


# Delete
def delete_book(isbn):
    if not book_exists(isbn):
        return False
    book = books[isbn]
    if book["available_copies"] != book["total_copies"]:
        return False
    del books[isbn]
    return True


def delete_member(member_id):
    member = find_member(member_id)
    if not member:
        return False
    if member["borrowed_books"]:
        return False
    members.remove(member)
    return True


# Borrow / Return
def borrow_book(isbn, member_id):
    if not book_exists(isbn):
        return False
    member = find_member(member_id)
    if not member:
        return False
    book = books[isbn]
    if book["available_copies"] <= 0:
        return False
    if len(member["borrowed_books"]) >= 3:
        return False
    book["available_copies"] -= 1
    member["borrowed_books"].append(isbn)
    return True


def return_book(isbn, member_id):
    if not book_exists(isbn):
        return False
    member = find_member(member_id)
    if not member:
        return False
    if isbn not in member["borrowed_books"]:
        return False
    member["borrowed_books"].remove(isbn)
    book = books[isbn]
    if book["available_copies"] < book["total_copies"]:
        book["available_copies"] += 1
    # safety: never exceed total_copies
    if book["available_copies"] > book["total_copies"]:
        book["available_copies"] = book["total_copies"]
    return True