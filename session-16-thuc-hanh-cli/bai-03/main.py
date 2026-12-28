"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            sub = input("Xếp theo (1-2): ").strip()
            if sub not in ("1", "2"):
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue
            mode = "gio" if sub == "1" else "ghe"
            rows, passes = sort_shows(shows, mode)
            for ma, ten, gio, ghe in rows:
                ghe_text = "Hết vé" if ghe == 0 else f"{ghe} ghế trống"
                print(f"{ma} | {gio} | {ten} | {ghe_text}")
            print(f"(xếp xong sau {passes} lượt)")
        elif choice == "2":
            ma = input("Mã suất: ")
            ten = input("Tên phim: ")
            gio = input("Giờ chiếu (HH:MM): ")
            ghe = input("Số ghế trống: ")
            try:
                ma_moi = add_show(shows, ma, ten, gio, ghe)
                print(f"Đã thêm suất {ma_moi}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            ma = input("Mã suất: ")
            ve = input("Số vé: ")
            try:
                con_lai = book(shows, ma, ve)
                print(f"Đặt vé thành công. Còn {con_lai} ghế")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
