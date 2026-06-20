from abc import ABC, abstractmethod

class BaseItem(ABC):
    @abstractmethod
    def show_info(self): pass

class Book(BaseItem):
    def __init__(self, id, title, author, quantity):
        self.id = id
        self.title = title
        self.author = author
        self._quantity = quantity

    @property
    def quantity(self): return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0: raise ValueError("Số lượng không thể âm!")
        self._quantity = value

    def show_info(self):
        return f"{self.id} | {self.title} | {self.author} | {self._quantity}"