# demo.py
"""
Demo script
"""

from operation import *

# Initialize demo data (GENRES is in operations)
print("=== DEMO: Library System ===\n")

# Add books
print("Adding books...")
add_book("B001", "Python Basics", "John Doe", "Non-Fiction", 3)
add_book("B002", "Dune", "Frank Herbert", "Sci-Fi", 2)
add_book("B003", "Mystery Manor", "A. Writer", "Mystery", 1)
add_book("B004", "Romance Novel", "Love Author", "Romance", 1)
add_book("B005", "Fantasy Tale", "F. Story", "Fantasy", 2)
print("Books:", books, "\n")

# Add members
print("Adding members...")
add_member("M100", "Alice Smith", "alice@example.com")
add_member("M101", "Bob Jones", "bob@example.com")
add_member("M102", "Cara Lane", "cara@example.com")
print("Members:", members, "\n")

# Search by author
print("Search by author 'Frank':", search_books("Frank", by="author"))

# Borrow operations
print("\nBorrow operations:")
print("Alice borrows B001:", borrow_book("B001", "M100"))
print("Bob borrows B002:", borrow_book("B002", "M101"))
print("Cara borrows B003:", borrow_book("B003", "M102"))
print("Attempt Cara borrows B003 again (should fail):", borrow_book("B003", "M102"))

print("\nState after borrows:")
print("Books:", books)
print("Members:", members)

# Return
print("\nReturn operation:")
print("Alice returns B001:", return_book("B001", "M100"))
print("State after return:")
print("Books:", books)
print("Members:", members)

# Update book
print("\nUpdate book B005 total copies to 3:", update_book("B005", total_copies=3))
print("Books:", books)

# Delete attempt when borrowed
print("\nAttempt to delete B002 (borrowed by Bob):", delete_book("B002"))
print("Bob returns B002:", return_book("B002", "M101"))
print("Now delete B002:", delete_book("B002"))
print("Final Books:", books)

print("\n=== DEMO Complete===")