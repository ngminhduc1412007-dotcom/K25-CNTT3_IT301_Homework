# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | không có | in ra danh sách đơn và tổng tiền thu hộ | nếu không có đơn thì thông báo không có đơn |
| 2 | string, integer | in ra thông tin cần điền (mã đơn, tên người nhận, địa chỉ giao hàng, số tiển cần thu hộ) | mã trống, mã đã tồn tại, người nhận trống, quận trống, tiền thu hộ không phải số nguyên không âm |
| 3 | string | yêu cầu nhập mã đơn | in ra thông tin đơn hàng | không tìm thấy đơn hàng có mã vừa nhập |
| 4 | string | yêu cầu nhập tên quận | in ra thông tin đơn cần giao đến quận đó | không tìm thấy tên quận |
| Menu | integer | hiển thị chức năng yêu cầu | thông báo không được nhập chữ hoặc chọn chức năng không tồn tại |

## 2. Luồng chương trình
Khởi tạo danh sách từ make_orders().

Vòng lặp: in menu cho đến khi người dùng chọn (5) thoát 

    Chọn 1: in ra danh sách đơn và tổng tiền thu hộ

    Chọn 2: 
        Mã đơn tự tăng trong hệ thống
        Yêu cầu người dùng nhập tên người nhận (kiểm tra rỗng)
        Yêu cầu người dùng nhập số điện thoại (kiểm tra rỗng, nhập sai dữ liệu, format số điện thoại)
        Yêu cầu người dùng nhập địa chỉ giao hàng (kiểm tra rỗng)
        Yêu cầu người dùng nhập số tiền cần thu hộ (kiểm tra rỗng, nhập sai kiểu dữ liệu)
        Thỏa mãn điều kiện thì tiến hành thêm mới vào list

    Chọn 3: 
        Yêu cầu người dùng nhập mã đơn cần tra cứu
            Tìm thấy mã: in ra thông tin đơn cần tra cứu
            Không tìm thấy mã: thông báo không tìm thấy

    Chọn 4: 
        Yêu cầu người dùng nhập tên quận cần tra cứu
            Tìm thấy quận: in ra đơn của quận
            Không tìm thấy quận: thông báo không tìm thấy

    Chọn 5: thoát chương trình (thoát vòng lặp)

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n |
| Mã không có | 5 | n |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1 | O(n) | duyệt qua toàn bộ các đơn |
| 2 | O(n) | trước khi thêm phải duyệt toàn bộ list để kiểm tra trùng mã |
| 2 | O(1) | thêm 1 phần tử vào cuối list |
| 3 | O(n) | trường hợp xấu nhất (ở cuối hoặc không có) phải duyệt hết n đơn |
| 4 | O(n) | phải duyệt hết n đơn để đếm |
