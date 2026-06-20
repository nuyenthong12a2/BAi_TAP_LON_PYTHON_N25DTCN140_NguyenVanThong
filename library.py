class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self, book): self.books.append(book)
    
    def view_books(self):
        if not self.books: print("Thư viện chưa có sách!")
        for b in self.books: print(b.show_info())

    def search_book(self, book_id):
        for b in self.books:
            if b.id == book_id: return b
        return None

    def delete_book(self, book_id):
        b = self.search_book(book_id)
        if b:
            self.books.remove(b)
            return True
        return False

    def add_student(self, student): self.students.append(student)

    def view_students(self):
        if not self.students: print("Chưa có sinh viên!")
        for s in self.students: print(s.show_info())

    def search_student(self, student_id):
        for s in self.students:
            if s.id == student_id: return s
        return None

    def delete_student(self, student_id):
        s = self.search_student(student_id)
        if s:
            self.students.remove(s)
            return True
        return False

    def borrow_book(self, book_id):
        b = self.search_book(book_id)
        if not b: raise ValueError("Book not found")
        if b.quantity <= 0: raise ValueError("Sách đã hết!")
        b.quantity -= 1
        return f"Mượn thành công: {b.title}"

    def return_book(self, book_id):
        b = self.search_book(book_id)
        if not b: raise ValueError("Book not found")
        b.quantity += 1
        return f"Trả thành công: {b.title}"