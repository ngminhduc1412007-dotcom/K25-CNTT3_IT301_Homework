"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    s = text.strip().upper()
    if len(s) < 2 or not (s[:-1].isascii() and s[:-1].isdigit()):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    hang = int(s[:-1])
    chu = s[-1]
    if not (1 <= hang <= 40) or chu not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return (hang, chu)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    ten = name.strip().lower()
    for i, nhom in enumerate(GROUPS):
        if nhom.lower() == ten:
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ma = ticket.strip().upper()
    if len(ma) != 6 or not ma.startswith("VJ") or not (ma[2:].isascii() and ma[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    if any(p[0].upper() == ma for p in passengers):
        raise ValueError(f"Hành khách đã check-in: {ma}")

    nhom = GROUPS[group_rank(group)]
    hang, chu = parse_seat(seat)
    ghe = f"{hang}{chu}"

    if any(p[2].upper() == ghe for p in passengers):
        raise ValueError(f"Ghế {ghe} đã có người")

    passengers.append([ma, nhom, ghe])
    return ma


def _boarding_key(passenger):
    """Khóa so sánh 3 tiêu chí: nhóm tăng, hàng giảm (-hang), chữ ghế tăng."""
    hang, chu = parse_seat(passenger[2])
    return (group_rank(passenger[1]), -hang, chu)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    arr = [p[:] for p in passengers]
    for i in range(1, len(arr)):
        current = arr[i]
        key_current = _boarding_key(current)
        j = i - 1
        while j >= 0 and _boarding_key(arr[j]) > key_current:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    s = str(k_text).strip()
    if isinstance(k_text, bool) or not (s.isascii() and s.isdigit()):
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    k = int(s)
    if not (1 <= k <= n):
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    invited = [p[0] for p in boarding_order(passengers)[:k]]
    passengers[:] = [p for p in passengers if p[0] not in invited]
    return invited
