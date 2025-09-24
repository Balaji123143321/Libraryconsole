from exception import ISBNAlreadyExistsError,ISBNDoesNotExistsError,BookNotAvailableError
from issue import Issue

class BookInventory:
    Book_List=[]
    Isbn_List=[]
    Issued_Book_List=[]
    Issued_Isbn_List=[]
    issued_books = []

    @staticmethod
    def add_book(Book):
        if Book.ISBN in BookInventory.Isbn_List:
            raise ISBNAlreadyExistsError(f"ISBN {Book.ISBN} already exists.")
        BookInventory.Book_List.append(Book)
        BookInventory.Isbn_List.append(Book.ISBN)
        print(f"Book '{Book.book_name}' added successfully.")

    @staticmethod
    def issue_book(issue: Issue):
        isbn = issue.ISBN
        if isbn not in BookInventory.Isbn_List:
            raise ISBNDoesNotExistsError(f"ISBN {isbn} does not exist.")

        if isbn in BookInventory.Issued_Isbn_List:
            raise BookNotAvailableError(f"Book with ISBN {isbn} is already issued.")

        # Mark the book as issued and record issue info
        for book in BookInventory.Book_List:
            if book.ISBN == isbn:
                book.issue = True  # Ensure Book class has this attribute
                BookInventory.Issued_Book_List.append(book)
                BookInventory.Issued_Isbn_List.append(isbn)
                BookInventory.issued_books.append(issue)  # Store the issue record
                print(f"Book '{book.book_name}' issued successfully to {issue.student_name} on {issue.issue_date}.")
                break

    @staticmethod
    def show_issued_books():
        if not BookInventory.issued_books:  # Assuming issued_books holds all issued Issue objects
            print("No books have been issued yet.")
            return
        print("\nIssued Books Details:")
        print(f"{'ISBN':<15}{'Student Name':<20}{'Issue Date':<15}")
        for issue in BookInventory.issued_books:
            print(f"{issue.ISBN:<15}{issue.student_name:<20}{issue.issue_date:<15}")

    @staticmethod
    def show_inventory():
        if not BookInventory.Book_List:
            print("No books in inventory.")
            return

        print("\nNon-Issued Books:")
        print(f"{'ISBN':<15}{'Name':<30}{'Publication':<20}{'Category':<15}")

        non_issued_books_found = False
        for book in BookInventory.Book_List:
            if not book.issue:  # Check the issue flag
                non_issued_books_found = True
                print(f"{book.ISBN:<15}{book.book_name:<30}{book.publication:<20}{book.category:<15}")

        if not non_issued_books_found:
            print("All books are currently issued.")


