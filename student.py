from book import BaseItem

class Person:
    def __init__(self, name): self.name = name

class Student(Person, BaseItem):
    def __init__(self, id, name, class_name):
        super().__init__(name)
        self.id = id
        self.class_name = class_name
    
    def show_info(self):
        return f"{self.id} | {self.name} | {self.class_name}"