# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | không có | Xem lộ trình dạng: 1. Kho Quận 1 -> 2. Chợ Bến Thành -> ... | Lộ trình rỗng |
| 2 | number |  (vị trí 1 đến n + 1): in Đã chèn vào vị trí <i> (dịch <k> điểm) | vị trí sai/không nguyên, tên trống hoặc quá dài |
| 3 | number | (vị trí 1 đến n): in Đã xóa <tên> (dịch <k> điểm) | lộ trình rỗng, vị trí sai/không nguyên |
| 4 | number | (menu phụ): 1. đảo ngược; 2. bắt đầu từ điểm thứ k; in số lần đổi chỗ | menu phụ sai, k sai |
| menu | number/string | in menu để nhập lựa chọn và hiển thị chức năng | nhập sai vui thì được nhập lại |

## 2. Luồng chương trình

Khởi tạo route = make_route()

Vòng lặp: Hiển thị menu cho đến khi người dùng chọn (5) thoát

Chọn chức năng:

    Chọn 1:
        Hiển thị lộ trình theo thứ tự 1. ... -> 2. ...
        Nếu lộ trình trống thì thông báo lộ trình đang trống

    Chọn 2:
        Yêu cầu nhập vị trí chèn (1 đến n + 1) và tên điểm dừng
        Hợp lệ thì chèn vào đúng vị trí và in số điểm phải dịch
        Nhập sai thì thông báo lỗi, giữ nguyên lộ trình và quay lại menu

    Chọn 3:
        Yêu cầu nhập vị trí xóa (1 đến n)
        Hợp lệ thì xóa điểm dừng và in số điểm phải dịch
        Lộ trình rỗng hoặc nhập sai thì thông báo lỗi và quay lại menu

    Chọn 4:
        Hiển thị menu phụ (1. Đảo ngược  2. Bắt đầu từ điểm thứ k)
        Nếu chọn 1 thì đảo ngược cả lộ trình và in số lần đổi chỗ
        Nếu chọn 2 thì yêu cầu nhập điểm k, xoay lộ trình và in số lần đổi chỗ
        Chọn sai hoặc nhập k sai thì thông báo lỗi và quay lại menu

    Chọn 5:
        In lời chúc và thoát chương trình

    Chọn khác 1-5:
        Thông báo lựa chọn không hợp lệ và cho chọn lại

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n | n - pos + 1 |  0 | O(n) |
| Xóa | n - 1 | n - pos | 0 | O(n) |

## 4. Xoay bằng ba lần đảo

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu | ['Chợ Bến Thành', 'Kho Quận 1', 'Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền'] |
| Đảo đoạn sau | ['Chợ Bến Thành', 'Kho Quận 1', 'Thảo Điền', 'Landmark 81', 'Nhà thờ Đức Bà'] |
| Đảo cả list | ['Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền', 'Kho Quận 1', 'Chợ Bến Thành'] |

Số lần đổi chỗ, bộ nhớ phụ: đổi chỗ n lần, bộ nhớ phụ là O(1) trong khi cách cắt lát phải tạo thêm list mới tốn O(n) bộ nhớ phụ
