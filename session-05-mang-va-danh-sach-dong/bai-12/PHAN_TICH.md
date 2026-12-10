# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `remove_cancelled` | list | số nguyên là số đơn đã xóa | 2 đơn hủy liền nhau vẫn xóa đủ, không có đơn hủy trả về 0 và giữ nguyên |
| `keep_last` | list, number | int là số đơn cũ đã bỏ, orders bị sửa tại chỗ còn k đơn cuối | bẫy k >= len(orders) trả 0 và giữ nguyên, trả rỗng thành [] |
| `cleanup_message` | list, number | đã xóa a đơn, bỏ b đơn cũ, còn c đơn | |

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

Khi xóa 1 đơn giữa danh sách, tất cả cá đơn phía sau bị dồn lên trước 1 ô
Mỗi lần xóa phải dồn toàn bộ các đơn phía sau nên với 200000 đơn sẽ rất chậm

## 3. Cách dọn một lượt; chạy tay ví dụ

| Bước | Chỉ số đọc | Chỉ số ghi | List |
|---|---|---|---|
| 1 | 0 (GF1) | 0 -> 1 | [GF1, ...] |
| 2 | 1 (GF2 - hủy) | 1 | [GF1, ...] |
| 3 | 2 (GF3 - hủy) | 1 | [GF1, ...] |
| 4 | 3 (GF4) | 1 -> 2 | [GF1, GF4, ...] |
| 5 | 4 (GF5) | 2 -> 3 | [GF1, GF4, GF5, ...] |
| 6 | 5 (GF6 - hủy) | 3 | [GF1, GF4, GF5, ...] |
| 7 | 6 (GF7) | 3 -> 4 | [GF1, GF4, GF5, GF7, ...] |
| Cắt đuôi | - | xóa từ ô 4 | [GF1, GF4, GF5, GF7] |

## 4. keep_last có ghi đè không

Không ghi đè lên đơn chưa dời vì luôn dời các đơn mới từ phía sau lên các ô trống ở phía trước 

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| 7 đơn mẫu (có GF2, GF3 hủy liền nhau) | Xóa 3, còn [GF1, GF4, GF5, GF7] | Xóa 3, còn [GF1, GF4, GF5, GF7] |
| Kiểm tra cùng một list (same is orders) | True | True |
| Không có đơn hủy: [(A, DONE)] | Xóa 0, giữ nguyên | Xóa 0, giữ nguyên |
| Toàn bộ hủy / list rỗng | Xóa hết, còn [] | Xóa hết, còn [] |
| keep_last với k = 5 (>= len) và k = 0 | k=5: bỏ 0; k=0: còn [] | k=5: bỏ 0; k=0: còn [] |
| 200.000 đơn, giữ 1000 đơn cuối | Xóa 66667, bỏ 132333, còn 1000 (< 1s) | Xóa 66667, bỏ 132333, còn 1000 (< 1s) |

## 6. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ | O(n²) | O(1) |
| remove_cancelled | O(n) | O(1) |
| keep_last | O(n) | O(1) |
