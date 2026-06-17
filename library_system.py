from abc import ABC, abstractmethod
import time

class LibraryItem(ABC):
    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id # Will encapsulate this later

    @abstractmethod
    def check_borrowing_limit(self):
        pass