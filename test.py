# tests.py


from operation import *

# Reset global storage
books.clear()
members.clear()

# 1. Add book and verify
assert add_book("123456", "Python Basics", "John Doe", "Non-Fiction", 5) is True, "Failed to add valid book"
assert book_exists("123456") is True, "book_exists should be True after add"

# 2. Reject duplicate ISBN
assert add_book("123456", "Duplicate", "X", "Fiction", 1) is False, "Should not add duplicate ISBN"

# 3. Add member and verify
assert add_member("M001", "Alice", "alice@example.com") is True, "Failed to add member"
assert find_member("M001") is not None, "Member should exist after add"

# 4. Borrow logic: borrow up to 3 then fail
assert borrow_book("123456", "M001") is True
assert borrow_book("123456", "M001") is True
assert borrow_book("123456", "M001") is True
# 4th borrow should fail (limit reached)
assert borrow_book("123456", "M001") is False, "Should not allow more than 3 borrowed books per member"

# 5. Return a book and then allow borrowing again
assert return_book("123456", "M001") is True
assert borrow_book("123456", "M001") is True

# 6. Prevent deleting book while borrowed
# ensure at least one copy is borrowed by M001
assert delete_book("123456") is False, "Should not delete book that has borrowed copies"

# 7. Return all copies and delete book
# return while borrowed
while "123456" in find_member("M001")["borrowed_books"]:
    assert return_book("123456", "M001") is True
assert delete_book("123456") is True

# 8. Deleting member with borrowed books blocked
add_book("200", "ML 101", "Tom", "Non-Fiction", 2)
add_member("A01", "Mary", "mary@gmail.com")
assert borrow_book("200", "A01") is True
assert delete_member("A01") is False, "Should not delete member with borrowed books"
# cleanup
assert return_book("200", "A01") is True
assert delete_member("A01") is True
assert delete_book("200") is True

print(" All tests passed!")