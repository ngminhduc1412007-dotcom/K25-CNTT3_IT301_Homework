# Phân tích lỗi: bộ đệm điểm GPS

## 1. _size và _capacity sau 6 lần append (mã hiện tại)

| Lần append | _size | _capacity | Số tham chiếu chép thêm |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 3 | 1 |
| 3 | 3 | 3 | 0 |
| 4 | 4 | 5 | 3 |
| 5 | 5 | 5 | 0 |
| 6 | 6 | 7 | 5 |

Vì sao len ra 7: Vì __len__ trả về self._capacity (tổng số ô kể cả ô dự phòng) thay vì self._size (số điểm đã ghi thật sự).

## 2. Chỉ số _normalize_index cho qua; chỉ số trỏ vào ô dự phòng
- Với 6 điểm (_size = 6, _capacity = 7), mã hiện tại kiểm tra 0 <= index < _capacity (tức 0..6), nên cho qua các chỉ số 0..6 và -6..-1.
- Trong đó, chỉ số 6 trỏ vào ô dự phòng (chứa None) thay vì báo lỗi.

## 3. Tổng số lần chép khi mở rộng thêm 2 ô; Big-O
- Mở rộng khi _size đạt 1, 3, 5, ..., 9999. Tổng số tham chiếu phải chép là 1 + 3 + 5 + ... + 9999 = 5000² = 25.000.000 lần (tổng quát khoảng n² / 4).
- Big-O của một lần append trung bình: O(n).

## 4. Các lần mở rộng khi gấp đôi; vì sao 16.383
- Ghi 10 điểm: mở rộng khi _size đạt 1, 2, 4, 8 (lên dung lượng 2, 4, 8, 16), tổng số tham chiếu chép là 1 + 2 + 4 + 8 = 15.
- Với 10.000 điểm: lần mở rộng cuối cùng là từ 8.192 lên 16.384 ô, nên tổng số tham chiếu chép là 1 + 2 + 4 + ... + 8192 = 16.383.

## 5. Bộ nhớ dự phòng lớn nhất; đánh đổi
- Ngay sau khi mở rộng gấp đôi (khi có k + 1 phần tử trong mảng 2k ô), bộ nhớ dự phòng nhiều nhất gần bằng số phần tử hiện có (tối đa k - 1 ô trống).
- Đánh đổi: chấp nhận dư một phần bộ nhớ dự phòng (tối đa gần gấp đôi) để mỗi lần append đạt tốc độ trung bình O(1) khấu hao.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Mảng rỗng: DynamicArray(), đọc len và [0] | len = 0, đọc [0] báo IndexError | len = 0, đọc [0] báo IndexError |
| 6 điểm, đọc chỉ số size (points[6]) | Báo IndexError: Chỉ số ngoài phạm vi phần tử | Báo IndexError: Chỉ số ngoài phạm vi phần tử |
| 6 điểm, đọc chỉ số -size (points[-6]) | GPS1 | GPS1 |
| 8 lần append (đúng lúc đầy) | len = 8, copies = 1 + 2 + 4 = 7 | len = 8, copies = 7 |
