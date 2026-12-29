"""Chương trình menu dòng lệnh lịch khám Bệnh viện Tâm Anh. Chạy: python main.py"""
from lich_kham import make_visits, check_doctor, visits_of, add_visit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_rows(rows, start):
    """Có sẵn. In từng dòng "2. BS104 | 08:30 | BN2002" với vị trí bắt đầu start."""
    for k, (doctor, time, patient) in enumerate(rows, start):
        print("%d. %s | %s | %s" % (k, doctor, time, patient))


def lookup_menu(visits):
    """Chức năng 2: tra lượt khám của một bác sĩ."""
    code = input("Mã bác sĩ: ")
    try:
        doctor = check_doctor(code)
        start, rows = visits_of(visits, doctor)
        if not rows:
            print(f"{doctor}: chưa có lượt khám (vị trí chèn {start})")
        else:
            show_rows(rows, start)
            print(f"{doctor}: {len(rows)} lượt khám, từ vị trí {start} đến {start + len(rows) - 1}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def add_menu(visits):
    """Chức năng 3: thêm lượt khám mới vào đúng chỗ."""
    doctor = input("Mã bác sĩ: ")
    time_text = input("Giờ khám (HH:MM): ")
    patient = input("Mã bệnh nhân: ")
    try:
        pos = add_visit(visits, doctor, time_text, patient)
        clean_doctor = check_doctor(doctor)
        print(f"Đã thêm {clean_doctor} lúc {time_text.strip()} ở vị trí {pos}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    visits = make_visits()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                if not visits:
                    print("Chưa có lượt khám nào.")
                else:
                    show_rows(visits, 0)
            case "2":
                lookup_menu(visits)
            case "3":
                add_menu(visits)
            case "4":
                print(f"Lịch có {len(visits)} lượt khám. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
