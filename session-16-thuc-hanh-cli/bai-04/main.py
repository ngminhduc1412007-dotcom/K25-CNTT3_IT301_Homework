"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            if not passengers:
                print("Không còn khách chờ")
            else:
                for stt, (ma, nhom, ghe) in enumerate(boarding_order(passengers), 1):
                    print(f"{stt}. {ma} | {nhom} | ghế {ghe}")
        elif choice == "2":
            ma = input("Mã vé: ")
            nhom = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            ghe = input("Ghế: ")
            try:
                ma_chuan = check_in(passengers, ma, nhom, ghe)
                print(f"Đã check-in {ma_chuan}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            k_text = input("Số khách: ")
            try:
                invited = board(passengers, k_text)
                print("Mời lên máy bay:", ", ".join(invited))
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
