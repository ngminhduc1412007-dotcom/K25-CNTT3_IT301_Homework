# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | str | Danh sách theo thứ tự ưu tiên (trống thì in "Không còn khách chờ") | Không sửa danh sách gốc; cùng nhóm hàng lớn trước, cùng hàng chữ nhỏ trước |
| 2 | str | Đã check-in <MÃ> | Sai mã vé, trùng mã, sai nhóm, sai ghế, trùng ghế đều báo "Lỗi: ..." |
| 3 | str | Mời lên máy bay: <danh sách mã> và xoá khỏi hàng chờ | k = 0, k > số khách, hoặc chữ -> "Lỗi: Số khách phải từ 1 đến <n>" |
| 4 | str | Còn <n> khách chờ. Tạm biệt! | Khác 1..4 -> "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4." |

## 2. Luồng chương trình

- B1: Khởi tạo passengers = make_passengers().
- B2: Lặp vô hạn: in menu và đọc lựa chọn (1-4).
- B3:
  - 1: gọi boarding_order(passengers) rồi in danh sách (hoặc báo không còn khách chờ).
  - 2: nhập mã vé, nhóm, ghế; gọi check_in(...) (lỗi thì in "Lỗi: ...").
  - 3: nhập k; gọi board(passengers, k) rồi in danh sách mã được mời (lỗi thì in "Lỗi: ...").
  - 4: in số khách chờ còn lại, chào tạm biệt và dừng.

## 3. Khóa so sánh ba tiêu chí

Mỗi khách có 3 tiêu chí: nhóm tăng dần (0, 1, 2), hàng ghế **giảm dần** (40 về 1), chữ ghế tăng dần (A đến F).

Ta dùng khóa tuple: `(group_rank(nhom), -hang, chu)`.
Vì đổi `hang` thành số âm `-hang` nên hàng lớn có giá trị âm nhỏ hơn (ví dụ `-31 < -12`), giúp so sánh tuple tăng dần bình thường bằng dấu `<` vẫn xếp hàng lớn lên trước.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### Giải thuật
- B1: Chép `passengers` sang list mới `arr`.
- B2: Lặp `i` từ 1 đến `len(arr) - 1`: lấy `current = arr[i]`, dời các phần tử đứng trước có khóa lớn hơn `current` sang phải 1 ô, rồi chèn `current` vào chỗ trống.
- B3: Trả về `arr`.

### Lưu đồ

![alt text](image.png)

### Chạy tay trên 6 khách mẫu
Ban đầu: `[VJ1001(Thường, 12C), VJ1002(SkyBoss, 2A), VJ1003(Thường, 31F), VJ1004(Hỗ trợ đặc biệt, 18B), VJ1005(Thường, 31A), VJ1006(SkyBoss, 1C)]`

- Ban đầu (i = 0): `[VJ1001]`
- i = 1 (chèn VJ1002, SkyBoss): `[VJ1002, VJ1001]`
- i = 2 (chèn VJ1003, Thường 31F > 12C): `[VJ1002, VJ1003, VJ1001]`
- i = 3 (chèn VJ1004, Hỗ trợ đặc biệt): `[VJ1004, VJ1002, VJ1003, VJ1001]`
- i = 4 (chèn VJ1005, Thường 31A trước 31F): `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001]`
- i = 5 (chèn VJ1006, SkyBoss 1C sau 2A): `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`
