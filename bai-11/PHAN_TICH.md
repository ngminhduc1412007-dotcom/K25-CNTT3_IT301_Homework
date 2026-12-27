# Phân tích và thiết kế: xếp hạng theo đánh giá

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| summary | counts: list 5 số nguyên không âm | Bộ (tổng sao, số lượt đánh giá) | Bẫy 1: với [0, 0, 0, 0, 0] trả về (0, 0) |
| rank_products | products: list các bộ (mã, counts) | List các dòng: có hạng -> chưa có đánh giá -> bỏ qua | List rỗng trả []. Bẫy 1: chưa có đánh giá xếp cuối nhóm có hạng, theo mã tăng dần. Bẫy 2: sai dạng/số âm -> dòng Bỏ qua theo thứ tự nhận. Bẫy 3: cùng điểm -> nhiều lượt hơn trước -> mã nhỏ hơn trước. Bẫy 4: cùng hiện 4.67 -> so chính xác không làm tròn. Bẫy 5: 1.500 SP chạy dưới 3 giây |

## 2. So hai điểm trung bình không dùng phép chia

- Để so hai điểm trung bình s1/t1 và s2/t2 (với t1, t2 > 0), ta nhân chéo để so sánh s1 * t2 với s2 * t1:
  - s1 * t2 > s2 * t1: sản phẩm 1 đứng trước.
  - s1 * t2 < s2 * t1: sản phẩm 2 đứng trước.
  - s1 * t2 == s2 * t1: bằng điểm, so tiếp số lượt lớn hơn trước; nếu vẫn bằng thì so mã nhỏ hơn trước.
- Vì sao đúng: Vì t1 và t2 đều dương nên t1 * t2 > 0. Nhân cả hai vế của s1/t1 > s2/t2 với số dương t1 * t2 sẽ giữ nguyên chiều bất đẳng thức thành s1 * t2 > s2 * t1. Cách này chỉ dùng phép nhân số nguyên nên chính xác tuyệt đối, không bị sai số khi chia số thực.

## 3. Giải thuật từng bước và lưu đồ

Các bước của rank_products(products):
- B1: Nếu products rỗng thì trả về [].
- B2: Tạo 3 danh sách: nhóm có đánh giá, nhóm chưa có đánh giá, nhóm bỏ qua.
- B3: Duyệt từng (mã, counts) trong products:
  - Nếu counts không hợp lệ -> thêm dòng Bỏ qua vào nhóm bỏ qua.
  - Nếu hợp lệ, gọi summary(counts) lấy (tổng sao, số lượt): số lượt = 0 thì thêm mã vào nhóm chưa có đánh giá; ngược lại thêm (mã, tổng sao, số lượt) vào nhóm có đánh giá.
- B4: Xếp nhóm có đánh giá bằng Insertion Sort (điểm trung bình giảm dần -> số lượt giảm dần -> mã tăng dần).
- B5: Xếp nhóm chưa có đánh giá bằng Insertion Sort theo mã tăng dần.
- B6: Tạo các dòng kết quả theo đúng mẫu và ghép 3 nhóm lại rồi trả về.

![Ảnh lưu đồ](image.png)

## 4. Chọn thuật toán sắp xếp

- Chọn thuật toán Sắp xếp chèn (Insertion Sort).
- Lý do: Dữ liệu là danh sách sản phẩm tổng hợp từ kho (cỡ 1.500 sản phẩm). Insertion Sort dễ viết đúng với hàm so sánh nhiều tiêu chí, sắp xếp tại chỗ không tốn thêm bộ nhớ, và chạy thực tế 1.500 sản phẩm chỉ mất khoảng 0,1 giây (nhanh hơn nhiều so với giới hạn 3 giây).

## 5. Chạy tay kịch bản

| Mã | Tổng sao | Số lượt | Nhóm |
|---|---|---|---|
| SP201 | 60 | 13 | Có đánh giá |
| SP202 | 9 | 2 | Có đánh giá |
| SP203 | 27 | 6 | Có đánh giá |
| SP204 | 18 | 4 | Có đánh giá |
| SP209 | 0 | 0 | Chưa có đánh giá |
| SP205 | 14 | 3 | Có đánh giá |
| SP210 | - | - | Bỏ qua |
| SP206 | 2 | 2 | Có đánh giá |
| SP207 | 0 | 0 | Chưa có đánh giá |

Thứ tự nhóm có đánh giá sau mỗi lượt Insertion Sort:
- Ban đầu: [SP201]
- Chèn SP202 (4.50 < 4.62): [SP201, SP202]
- Chèn SP203 (4.50 == 4.50, 6 > 2): [SP201, SP203, SP202]
- Chèn SP204 (4.50 == 4.50, 2 < 4 < 6): [SP201, SP203, SP204, SP202]
- Chèn SP205 (4.67 > 4.62): [SP205, SP201, SP203, SP204, SP202]
- Chèn SP206 (1.00 nhỏ nhất): [SP205, SP201, SP203, SP204, SP202, SP206]

Nhóm chưa có đánh giá sau khi xếp theo mã: [SP207, SP209].

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| [] | [] | [] |
| [("P9", [0,0,0,0,0]), ("P2", [0,0,0,0,0])] | ["- P2 \| chưa có đánh giá", "- P9 \| chưa có đánh giá"] | Khớp hoàn toàn |
| [("P5", [1,2,-1,0,3]), ("P6", [1,2,3]), ("P1", [0,0,0,0,3])] | ["1. P1 \| 5.00 sao \| 3 đánh giá", "Bỏ qua P5: số đánh giá không hợp lệ", "Bỏ qua P6: số đánh giá không hợp lệ"] | Khớp hoàn toàn |
| [("SP202", [0,0,0,1,1]), ("SP204", [0,0,0,2,2]), ("SP200", [0,0,0,1,1])] | ["1. SP204 \| 4.50 sao \| 4 đánh giá", "2. SP200 \| 4.50 sao \| 2 đánh giá", "3. SP202 \| 4.50 sao \| 2 đánh giá"] | Khớp hoàn toàn |
| [("X", [0,0,0,1,2]), ("Y", [0,0,0,33,67])] | Y (4.67 sao, 100 lượt) đứng trước X (4.67 sao, 3 lượt) | Khớp hoàn toàn |
| 1.500 sản phẩm ngẫu nhiên | Chạy xong dưới 3 giây, hạng 1 đúng công thức chuẩn | Xong trong ~0,1 giây, đúng hạng 1 |

## 7. Độ phức tạp

- Hàm summary:
  - Thời gian: O(1) vì danh sách counts luôn có đúng 5 phần tử.
  - Bộ nhớ phụ: O(1) vì chỉ dùng các biến cộng dồn.
- Hàm rank_products (với n là số sản phẩm):
  - Thời gian: O(n^2) trong trường hợp xấu nhất do dùng Insertion Sort để xếp tối đa n sản phẩm (tách nhóm và tạo dòng kết quả chỉ tốn O(n)).
  - Bộ nhớ phụ: O(n) để lưu 3 danh sách nhóm tạm và danh sách các dòng kết quả trả về.
