from library import Library
from book import Book
from student import Student

def main():
    lib = Library()
    while True:
        print("\n--- LIBRARY MANAGEMENT ---")
        print ("1.Add Book")
        print ("2.View Books")
        print ("3.Search Book")
        print ("4.Delete Book")
        print ("5.Add Student")
        print ("6.View Student")
        print ("7.Search Student")
        print ("8.Delete Student")
        print ("9.Borrow Book")
        print ("10.Return Book")
        print ("0.Exits")
        try:
            choice = int(input("Nhập lựa chọn: "))
            if choice == 0: break
            
            if choice == 1:
                id = input("Mã sách: ")
                title = input("Tên sách: ")
                author = input("Tác giả: ")
                qty = int(input("Số lượng: "))
                lib.add_book(Book(id, title, author, qty))
            elif choice == 2: 
                lib.view_books()
            elif choice == 3:
                b = lib.search_book(input("Mã sách: "))
                print(b.show_info() if b else "Không tìm thấy!")
            elif choice == 4:
                print("Xóa thành công" if lib.delete_book(input("Mã sách: ")) else "Không tìm thấy!")
            elif choice == 5:
                id = input("Mã SV: "); name = input("Họ tên: "); cls = input("Lớp: ")
                lib.add_student(Student(id, name, cls))
            elif choice == 6: lib.view_students()
            elif choice == 9:
                print(lib.borrow_book(input("Mã sách cần mượn: ")))
            elif choice == 10:
                print(lib.return_book(input("Mã sách cần trả: ")))
        except Exception as e: print(f"Lỗi: {e}")

if __name__ == "__main__":
    main()