# Phân tích lỗi: điểm thưởng chuỗi ngày điểm danh

## 1. Ba câu hỏi kiểm tra cho streak_points (mã hiện tại)

| Câu hỏi | Trả lời | Đúng / Sai | Dòng lệnh |
|---|---|---|---|
| 1. Cơ sở trả đúng chưa? | Đặt `n == 1` trả về `0` (bỏ sót `n == 0`, và 1 ngày phải là 100 điểm) | Sai | Dòng 7-8 (`if n == 1: return 0`) |
| 2. Phần ghép đúng chưa? | Cộng thêm `n` thay vì `100 * n` | Sai | Dòng 9 (`streak_points(n - 1) + n`) |
| 3. Có tiến về cơ sở không? | Giảm `n - 1`: đúng với `n >= 1`, nhưng `n == 0` sẽ đi về âm vô tận | Sai với `n = 0` | Dòng 9 (`streak_points(n - 1)`) |

## 2. Chạy tay streak_points(3)

| Lời gọi | Gọi tiếp | Giá trị trả về |
|---|---|---|
| `streak_points(3)` | `streak_points(2) + 3` | `2 + 3 = 5` |
| `streak_points(2)` | `streak_points(1) + 2` | `0 + 2 = 2` |
| `streak_points(1)` | *(dừng ở cơ sở)* | `0` |

Lý do ra `5`: `streak_points(1)` trả về `0` (thay vì `100`), còn ngày 2 và 3 chỉ cộng `2` và `3` (thay vì `200` và `300`), nên tổng thành `0 + 2 + 3 = 5`.

## 3. streak_points(0) và cách sửa trường hợp cơ sở
- Với `streak_points(0)`, điều kiện `n == 1` bị bỏ qua nên lời gọi tiếp theo là `streak_points(-1)`, rồi `-2`, `-3`, ... đi mãi về phía số âm và không bao giờ chạm `n == 1` (gây `RecursionError`).
- Sửa trường hợp cơ sở thành đầu vào hợp lệ nhỏ nhất: `if n == 0: return 0`.

## 4. Phần ghép đúng
- Phần ghép `+ n` sai vì theo quy định, ngày thứ `n` được thưởng `100 * n` điểm chứ không phải `n` điểm.
- Phần ghép đúng: `return streak_points(n - 1) + 100 * n`.

## 5. Ba câu hỏi kiểm tra cho count_digits
1. **Cơ sở trả đúng chưa?** Sai ở mã cũ (`return 0`). Số nguyên dương có 1 chữ số (`n < 10`) phải trả về **`1`**.
2. **Phần ghép đúng chưa?** Đúng (`1 + count_digits(n // 10)`): bỏ đi chữ số cuối cùng thì tổng số chữ số bằng `1` cộng số chữ số của phần còn lại.
3. **Có tiến về cơ sở không?** Có, vì mỗi bước `n // 10` làm giá trị giảm đi ít nhất 10 lần nên chắc chắn xuống dưới `10`.

## 6. Số lần gọi đệ quy và Big-O
- Với chuỗi `n` ngày, `streak_points(n)` gọi từ `n` xuống `0`, tổng cộng **`n + 1` lần gọi đệ quy**.
- Độ phức tạp thời gian: **`O(n)`**.

## 7. Bộ dữ liệu thử

| Hàm | Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| `streak_points` | `0` | `0` | `0` |
| `streak_points` | `1` | `100` | `100` |
| `streak_points` | `7` | `2800` | `2800` |
| `count_digits` | `7` | `1` | `1` |
| `count_digits` | `45000` | `5` | `5` |
| `count_digits` | `1250000` | `7` | `7` |
