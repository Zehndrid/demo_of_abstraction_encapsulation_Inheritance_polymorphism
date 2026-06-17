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