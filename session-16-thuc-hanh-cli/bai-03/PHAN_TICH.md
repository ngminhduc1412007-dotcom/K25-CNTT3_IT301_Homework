# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | str | Danh sách từng suất dòng xếp xong sau K lượt | cùng khóa (S1 và S5 cùng 42 ghế): S1 đứng trước. Xem 2 kiểu liên tiếp không sửa lịch gốc |
| 2 | str/int | Đã thêm suất mới | Giờ sai, mã rỗng/trùng, tên trống, ghế ngoài 0..200 |
| 3 | str/int | Đặt vé thành công. Còn <k> ghế | Không có mã, vé ngoài 1..10 hoặc chữ, Vượt số ghế còn lại |
| 4. Thoát / Lựa chọn khác | str | dừng chương trình | Nhập khác 1..4 |

## 2. Luồng chương trình (cả menu phụ)

Khởi tạo mảng

Vòng lặp: in menu cho đến khi người dùng chọn (4) thoát

Chọn:
    1. in danh sách suất chiếu theo giờ chiểu hoặc ghế trống
    2. thêm dữ liệu và thông báo thêm thành công
    3. nhập mã suất, nhập số vé và thông báo đặt vé thành công
    4. thoát

## 3. Hàm so sánh cho hai cách xếp

Mỗi suất có dạng [mã, tên phim, giờ, số ghế] (trong đó chỉ số 0 là mã, 2 là giờ, 3 là số ghế). Ta viết hàm sai_thu_tu(a, b, mode) để kiểm tra khi a đứng trước b có cần đổi chỗ không:

- Xếp theo giờ (mode = "gio"):
  - Nếu giờ khác nhau: đổi chỗ khi a[2] > b[2] (đưa suất chiếu sớm lên trước).
  - Nếu cùng giờ: đổi chỗ khi a[0] > b[0] (đưa mã nhỏ lên trước).
- Xếp theo ghế trống (mode = "ghe"):
  - Nếu số ghế khác nhau: đổi chỗ khi a[3] < b[3] (đưa suất nhiều ghế lên trước).
  - Nếu cùng số ghế: đổi chỗ khi a[0] > b[0] (đưa mã nhỏ lên trước).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước
- B1: Tạo bản sao danh sách suất chiếu để không làm thay đổi lịch gốc; đặt số lượt passes = 0. Nếu danh sách rỗng hoặc có 1 suất thì trả về (bản sao, 0).
- B2: Lặp i từ 0 đến n - 2:
  - Tăng passes lên 1 và đặt cờ swapped = False.
  - Duyệt từng cặp kề nhau j từ 0 đến n - 2 - i: nếu sai_thu_tu(arr[j], arr[j + 1], mode) đúng thì đổi chỗ hai suất và bật swapped = True.
  - Sau vòng duyệt, nếu swapped vẫn là False (không có cặp nào đổi chỗ) thì dừng sớm ngay.
- B3: Trả về (danh sách đã xếp, passes).

### Lưu đồ

![alt text](image.png)

### Chạy tay xếp theo giờ trên 5 suất mẫu
Danh sách ban đầu: [S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]

- Lượt 1: đổi (S1, S2), (S1, S3), (S1, S4); giữ (S1, S5) -> [S2, S3, S4, S1, S5], swapped = True.
- Lượt 2: giữ (S2, S3); đổi (S3, S4); giữ (S3, S1) -> [S2, S4, S3, S1, S5], swapped = True.
- Lượt 3: giữ (S2, S4); giữ (S4, S3) -> [S2, S4, S3, S1, S5], swapped = False -> Dừng sớm (xong sau 3 lượt).

Vì sao lượt 3 không đổi chỗ vẫn phải chạy: Vì ở lượt 2 vừa có đổi chỗ (swapped = True) nên chương trình chưa chắc danh sách đã xong hẳn; nó phải chạy thêm lượt 3 để kiểm tra lại, khi thấy không còn cặp nào đổi chỗ (swapped = False) thì mới dừng.