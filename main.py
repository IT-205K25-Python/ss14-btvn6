grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def find_student_index(book, student_id):
    """Tìm vị trí học sinh theo mã ID."""
    student_id = student_id.strip().upper()

    for index, student in enumerate(book):
        if student["id"] == student_id:
            return index

    return -1


def input_score(message):
    """Nhập và kiểm tra điểm số từ 0 đến 10."""
    while True:
        try:
            score = float(input(message))

            if score < 0 or score > 10:
                print("Lỗi: Điểm phải nằm trong khoảng từ 0 đến 10!")
                continue

            return score

        except ValueError:
            print("Lỗi: Vui lòng nhập điểm bằng số!")


def display_grades(book):
    """Hiển thị bảng điểm học sinh."""
    if len(book) == 0:
        print("Hệ thống chưa có dữ liệu học sinh.")
        return

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB':<5}")
    print("-" * 70)

    for student in book:
        math_score = student["info"][0]
        english_score = student["info"][1]
        average = (math_score + english_score) / 2

        print(
            f"{student['id']:<6} | "
            f"{student['name']:<20} | "
            f"{math_score:<9} | "
            f"{english_score:<8} | "
            f"{average:.2f}"
        )

    print("-" * 70)


def add_student(book):
    """Thêm hồ sơ học sinh mới."""
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip().upper()

        if student_id == "":
            print("Lỗi: Mã học sinh không được để trống!")
            continue

        if find_student_index(book, student_id) != -1:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
            continue

        break

    while True:
        name = input("Nhập tên học sinh: ").strip()

        if name == "":
            print("Lỗi: Tên học sinh không được để trống!")
            continue

        break

    math_score = input_score("Nhập điểm Toán: ")
    english_score = input_score("Nhập điểm Anh: ")

    new_student = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }

    book.append(new_student)

    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")


def update_scores(book):
    """Cập nhật điểm số bằng cách ghi đè tuple mới."""
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()
    index = find_student_index(book, student_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")
        return

    new_math_score = input_score("Nhập điểm Toán mới: ")
    new_english_score = input_score("Nhập điểm Anh mới: ")

    book[index]["info"] = (new_math_score, new_english_score)

    print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")


def delete_student(book):
    """Xóa hồ sơ học sinh khỏi danh sách."""
    student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()
    index = find_student_index(book, student_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")
        return

    del book[index]

    print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")


def main():
    """Điều khiển menu chính của chương trình."""
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_grades(grade_book)
        elif choice == "2":
            add_student(grade_book)
        elif choice == "3":
            update_scores(grade_book)
        elif choice == "4":
            delete_student(grade_book)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lỗi: Chức năng không hợp lệ! Vui lòng chọn từ 1 đến 5.")


main()
