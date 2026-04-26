from datetime import datetime, timedelta

class Library:
    def __init__(self):
        # Dictionary to store books
        # book_id : {title, author, available, issued_to, issue_date, duration}
        self.books = {}

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")

        self.books[book_id] = {
            "title": title,
            "author": author,
            "available": True,
            "issued_to": None,
            "issue_date": None,
            "duration": None
        }
        print("Book added successfully!\n")

    def display_books(self):
        print("\nLibrary Books:")
        for book_id, info in self.books.items():
            status = "Available" if info["available"] else f"Issued to {info['issued_to']}"
            print(f"{book_id} | {info['title']} | {info['author']} | {status}")
        print()

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")

        if book_id in self.books and self.books[book_id]["available"]:
            student = input("Enter Student Name: ")
            duration = int(input("Enter duration (days): "))

            self.books[book_id]["available"] = False
            self.books[book_id]["issued_to"] = student
            self.books[book_id]["issue_date"] = datetime.now()
            self.books[book_id]["duration"] = duration

            print("Book issued successfully!\n")
        else:
            print("Book not available or invalid ID\n")

    def return_book(self):
        book_id = input("Enter Book ID to return: ")

        if book_id in self.books and not self.books[book_id]["available"]:
            issue_date = self.books[book_id]["issue_date"]
            duration = self.books[book_id]["duration"]

            due_date = issue_date + timedelta(days=duration)
            today = datetime.now()

            fine = 0
            if today > due_date:
                late_days = (today - due_date).days
                weeks_late = late_days // 7 + 1
                fine = weeks_late * 10   # progressive fine: $10 per week

            print(f"Fine: ${fine}")

            # Reset book status
            self.books[book_id]["available"] = True
            self.books[book_id]["issued_to"] = None
            self.books[book_id]["issue_date"] = None
            self.books[book_id]["duration"] = None

            print("Book returned successfully!\n")
        else:
            print("Invalid return\n")

    def menu(self):
        while True:
            print("Library Menu")
            print("1. Add Book")
            print("2. Display Books")
            print("3. Issue Book")
            print("4. Return Book")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_book()
            elif choice == "2":
                self.display_books()
            elif choice == "3":
                self.issue_book()
            elif choice == "4":
                self.return_book()
            elif choice == "5":
                print("Exiting system...")
                break
            else:
                print("Invalid choice\n")


# Run system
lib = Library()
lib.menu()
