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