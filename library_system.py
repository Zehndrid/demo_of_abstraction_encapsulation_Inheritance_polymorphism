# ---------------------------------------------------------
# Final Project: OOP Implementation Demo
# Author: Dan Efraim V. Hernandez
# Description: I built this script to demonstrate Abstraction,
# Encapsulation, Inheritance, and Polymorphism using a Library System.
# ---------------------------------------------------------

from abc import ABC, abstractmethod
import time

class LibraryItem(ABC):
    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id # Will encapsulate this later

    @abstractmethod
    def check_borrowing_limit(self):
        pass

class LibraryItem(ABC):
    def __init__(self, title, item_id):
        self.title = title
        # I made this private so users can't change IDs directly
        self.__item_id = item_id 

    def get_item_id(self):
        return self.__item_id

    @abstractmethod
    def check_borrowing_limit(self):
        pass

class Book(LibraryItem):
    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

class Book(LibraryItem):
    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    # I am overriding the abstract method here specifically for Books
    def check_borrowing_limit(self):
        return "Allowed to borrow for 14 days."
    
class Magazine(LibraryItem):
    def __init__(self, title, item_id, issue_month):
        super().__init__(title, item_id)
        self.issue_month = issue_month

class Magazine(LibraryItem):
    def __init__(self, title, item_id, issue_month):
        super().__init__(title, item_id)
        self.issue_month = issue_month

    # I am providing a different limit here to show polymorphism in action
    def check_borrowing_limit(self):
        return "Allowed to borrow for 3 days only."
    
if __name__ == "__main__":
    # I am instantiating the objects here for testing
    python_book = Book("Advanced Python", "BK-1001", "Guido van Rossum")
    tech_mag = Magazine("Tech Monthly", "MG-2005", "June 2026")


    # I am building the interactive menu for the user
    while True:
        print("\nAvailable Items:")
        print("1. Advanced Python (Book)")
        print("2. Tech Monthly (Magazine)")
        print("3. Exit System")

        try:
            user_choice = int(input("\nEnter the number of the item you want to scan: "))

            if user_choice == 1:
                print("\n[Scanning Book...]")
                time.sleep(1)
                print(f"Item: {python_book.title}")
                print(f"ID: {python_book.get_item_id()}") 
                print(f"Rule: {python_book.check_borrowing_limit()}")

            elif user_choice == 2:
                print("\n[Scanning Magazine...]")
                time.sleep(1)
                print(f"Item: {tech_mag.title}")
                print(f"ID: {tech_mag.get_item_id()}") 
                print(f"Rule: {tech_mag.check_borrowing_limit()}")

            elif user_choice == 3:
                print("\n[System shutting down. Goodbye!]")
                break
            else:
                print("\n[!] Invalid selection. Please choose 1, 2, or 3.")

        except ValueError:
            # I added this exception handling so the program won't crash if the user types a letter
            print("\n[!] Error: Please enter a numeric value.")