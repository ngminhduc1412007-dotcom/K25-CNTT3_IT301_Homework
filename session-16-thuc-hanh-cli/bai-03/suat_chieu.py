"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    texts = text.strip()
    if len(texts) != 5 or texts[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hours = texts[:2]
    minutes = texts[3:]
        
    if not (hours.isdigit() and minutes.isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    h = int(hours)
    m = int(minutes)

    if not (8 <= h <= 23 and 0 <= m <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    return texts

def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    ma_code = code.strip().upper()
    for show in shows:
        if show[0].upper() == ma_code:
            return show
    raise ValueError(f"Không có suất {ma_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    ma_code = code.strip().upper()
    for show in shows:
        if show[0].upper() == ma_code or ma_code == "":
            raise ValueError(f"Mã suất trống hoặc đã có: {ma_code}")

    ten_phim = film.strip()
    if ten_phim == "":
        raise ValueError("Tên phim không được để trống")

    gio = check_time(time_text)
    string = str(seats_text).strip()
    if not string.isdecimal():
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    ghe = int(string)
    if not (0 <= ghe <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([ma_code, ten_phim, gio, ghe])
    return ma_code
    

def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    arr = [row[:] for row in shows]
    n = len(arr)
    if n <= 1:
        return (arr, 0)

    passes = 0
    for i in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            a = arr[j]
            b = arr[j + 1]
            if mode == "gio":
                sai = (a[2] > b[2]) or (a[2] == b[2] and a[0] > b[0])
            else:
                sai = (a[3] < b[3]) or (a[3] == b[3] and a[0] > b[0])
            if sai:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return (arr, passes)


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    s = str(qty_text).strip()
    if not s.isdecimal():
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(s)
    if not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
