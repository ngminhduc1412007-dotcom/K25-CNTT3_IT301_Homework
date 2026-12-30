# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | str | in tên từng bưu cục và số bưu phẩm | bưu cục rỗng vẫn hiện 0 bưu phẩm |
| 2 | str | nhập số bưu cục, mã VP, giờ nhận và báo đã nhận | báo lỗi đúng thứ tự: sai bưu cục, sai mã, trùng mã, sai giờ, giờ sớm hơn bưu phẩm cuối |
| 3 | str | in bảng kê chung và tổng số bưu phẩm, số phép so sánh | rỗng trả [], 0 phép; 1 bưu cục trả list mới; không sửa dữ liệu gốc |
| 4 | str | nhập giờ bắt đầu, kết thúc và in các bưu phẩm trong khung giờ | sai giờ hoặc giờ bắt đầu muộn hơn kết thúc báo lỗi; không có thì báo trống |
| 5 | str | thoát và in Tạm biệt! | nhập khác 1..5 báo lựa chọn không hợp lệ |

## 2. Luồng chương trình

1. Khởi tạo danh sách các bưu cục mẫu
2. Vòng lặp: in menu cho đến khi người dùng chọn (5) thoát
3. Lựa chọn:
    Chọn 1: in các bưu cục và số bưu phẩm
    Chọn 2: nhập số bưu cục, mã bưu phẩm, giờ nhận rồi thêm vào bưu cục
    Chọn 3: trộn lần lượt các bưu cục và in bảng kê chung kèm số phép so sánh
    Chọn 4: nhập khung giờ, lọc bảng kê chung rồi in kết quả
    Chọn 5: thoát và in lời chào

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

- Giải thuật merge_all: tạo kết quả ban đầu rỗng và biến đếm 0; duyệt từng bưu cục rồi gọi hàm để trộn dần vào result và cộng dồn số phép so sánh
- Lưu đồ: Bắt đầu -> Khởi tạo result = [], đếm = 0 -> Còn bưu cục? -> (Có) Trộn result với bưu cục tiếp theo và cộng số phép so sánh -> (Không) Trả về result và tổng phép so sánh
- Chạy tay trên 3 bưu cục mẫu:
  - Sau bưu cục 1 (Cầu Giấy): [VP1001, VP1004, VP1007], tổng 0 phép so sánh
  - Sau bưu cục 2 (Hà Đông): [VP1001, VP1002, VP1004, VP1005, VP1007], tổng 4 phép so sánh
  - Sau bưu cục 3 (Long Biên): [VP1003, VP1001, VP1002, VP1004, VP1006, VP1005, VP1007, VP1008], tổng 11 phép so sánh

## 4. Quy định cùng giờ

Trong merge_all, bưu cục đứng trước được trộn trước nên luôn nằm bên trái (left), bưu cục sau nằm bên phải (right). Trong merge_two dùng điều kiện `<=` khi so sánh giờ nên hai bưu phẩm cùng giờ sẽ luôn lấy bên trái trước, giữ đúng thứ tự bưu cục đứng trước đi trước

## 5. Chi phí khi có k bưu cục

Khi có k bưu cục mỗi bưu cục m bưu phẩm, trộn lần lượt từ đầu đến cuối phải chép khoảng k^2 * m / 2 phần tử. Để tốn ít hơn, có thể chia đôi danh sách k bưu cục và trộn từng cặp theo kiểu cây Merge sort (chỉ tốn cỡ k * m * log2(k))