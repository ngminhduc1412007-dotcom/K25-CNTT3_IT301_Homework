# Phân tích và thiết kế: hàng chờ ưu tiên khách TikiNOW

## 1. Input / Output

| Hàm / phương thức | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add` | string, bool | Thêm vào cuối hàng tương ứng, trả True | Mã đã có trong một trong hai hàng trả False, giữ nguyên hàng |
| `serve` | không có | Mã khách được phục vụ tiếp theo | Cả hai hàng rỗng: trả None; chỉ 1 loại: phục vụ loại đó; đủ 3 VIP liên tiếp và có khách thường: phục vụ khách thường |
| `waiting` | không có | số VIP, số thường đang chờ | Hàng rỗng trả (0, 0) |
| `serve_all` | desk (PriorityDesk) | List mã khách theo thứ tự phục vụ đến khi hết hàng | Cả hai hàng rỗng: trả [] |

## 2. Thông tin lưu thêm; bảng điều kiện chọn hàng
Ngoài hai hàng chờ vip và normal, cần lưu thêm:
- Biến đếm _vip_streak là số khách VIP đã phục vụ liên tiếp từ lần phục vụ khách thường gần nhất, ban đầu bằng 0
- Tập _codes chứa các mã đang chờ để kiểm tra trùng nhanh trong O(1)

| VIP đang chờ | Thường đang chờ | Số VIP liên tiếp | Phục vụ |
|---|---|---|---|
| Không | Không | Bất kỳ | Không phục vụ (trả None) |
| Có | Không | Bất kỳ | Khách VIP (_vip_streak += 1) |
| Không | Có | Bất kỳ | Khách thường (_vip_streak = 0) |
| Có | Có | < 3 | Khách VIP (_vip_streak += 1) |
| Có | Có | >= 3 | Khách thường (_vip_streak = 0) |

## 3. Chạy tay ví dụ và bẫy 3

| Lượt | Hàng VIP | Hàng thường | Số VIP liên tiếp | Phục vụ |
|---|---|---|---|---|
| 1 | [V1, V2, V3, V4, V5] | [T1, T2] | 0 -> 1 | V1 |
| 2 | [V2, V3, V4, V5] | [T1, T2] | 1 -> 2 | V2 |
| 3 | [V3, V4, V5] | [T1, T2] | 2 -> 3 | V3 |
| 4 | [V4, V5] | [T1, T2] | 3 -> 0 | T1 |
| 5 | [V4, V5] | [T2] | 0 -> 1 | V4 |
| 6 | [V5] | [T2] | 1 -> 2 | V5 |
| 7 | [] | [T2] | 2 -> 0 | T2 |

Bẫy 3 : Sau khi phục vụ 3 VIP (V1, V2, V3) lúc hàng thường rỗng, _vip_streak = 3. Khi T1 (thường) và V4 (VIP) cùng vào hàng, ở lượt tiếp theo vì _vip_streak >= 3 và có T1 đang chờ nên T1 được phục vụ ngay và _vip_streak đặt lại về 0

## 4. Vì sao dùng deque
- Thao tác phục vụ luôn lấy khách ở đầu hàng (popleft). Với deque, cả append (vào cuối) và popleft (lấy đầu) đều chỉ tốn O(1). Nếu dùng list Python, pop(0) phải dời toàn bộ các khách phía sau sang trái nên tốn O(n) mỗi lượt, phục vụ n khách thành O(n²)
- Nếu đổi quy tắc thành "5 VIP rồi 2 khách thường": đặt 2 hằng số VIP_STREAK = 5, NORMAL_STREAK = 2 và thêm biến đếm _normal_streak song song với _vip_streak để sau này đổi số không cần sửa logic

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| VIP: V1..V5, Thường: T1, T2 | [V1, V2, V3, T1, V4, V5, T2] | [V1, V2, V3, T1, V4, V5, T2] |
| Chỉ có VIP: V1..V4 | [V1, V2, V3, V4] (không dừng sau 3) | [V1, V2, V3, V4] |
| Chỉ có thường: T1, T2 | [T1, T2] | [T1, T2] |
| Bẫy 3: phục vụ 3 VIP rồi mới thêm T1, V4..V7, T2 | [T1, V4, V5, V6, T2, V7] | [T1, V4, V5, V6, T2, V7] |
| Thêm trùng T1 (cùng loại và đổi sang VIP) | False, waiting = (1, 1) | False, waiting = (1, 1) |
| Hàng rỗng, thêm lại và 8.000 khách | serve() = None, 8.000 khách < 1s | serve() = None, 8.000 khách < 1s |

## 6. Độ phức tạp
(Với v là số khách VIP, t là số khách thường đang chờ)
- add: O(1) trung bình (nhờ dùng set _codes kiểm tra trùng; nếu không dùng set mà duyệt deque thì là O(v + t))
- serve: O(1) (popleft trên deque và remove trên set)
- waiting: O(1) (đọc len của hai deque)
- serve_all: O(v + t) (gọi serve đúng v + t lần, mỗi lần O(1))
