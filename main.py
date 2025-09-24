from book import Book
from book_inventory import BookInventory
from exception import ISBNAlreadyExistsError, ISBNDoesNotExistsError, BookNotAvailableError
from issue import Issue
class MainClass:
    @staticmethod
    def read_book_details():
        try:
                n = int(input("Enter the number of books to add: "))
                for _ in range(n):
                    print("\nEnter book details:")
                    ISBN = input("ISBN: ")
                    name = input("Book Name: ")
                    publication = input("Publication: ")
                    category = input("Category: ")
                    print(f"[DEBUG]creating book:{ISBN},{name},{publication},{category}")
                     book = Book(ISBN, name, publication , category)
                    try:
                        BookInventory.add_book(book)
                    except ISBNAlreadyExistsError as e:
                        print(e)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    @staticmethod
    def read_issue_details():
        try:
            m = int(input("Enter the number of books to issue: "))
            for _ in range(m):
                print("\nEnter issue details:")
                ISBN = input("ISBN: ")
                student_name = input("Student Name: ")
                issue_date = input("Issue Date: ")
                issue = Issue(ISBN, student_name, issue_date)
                try:
                    BookInventory.issue_book(issue)
                except (ISBNDoesNotExistsError,BookNotAvailableError) as e:
                    print(e)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    @staticmethod
    def show_non_issued_books():
        BookInventory.show_inventory()
def main_menu():
    while True:
        print("\n==== E-Library Console Application ====")
        print("1. Add Books")
        print("2. Issue Books")
        print("3. Show Non-Issued Books")
        print("4. Show Issued Books")
        print("5. Exit")

        choice = input("Enter your choice (1-4): ")
        if choice == '1':
            MainClass.read_book_details()
        elif choice == '2':
            MainClass.read_issue_details()
        elif choice == '3':
            MainClass.show_non_issued_books()
        elif choice == '4':
            BookInventory.show_issued_books()
        elif choice == '5':
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
if __name__=="__main__":
    main_menu()