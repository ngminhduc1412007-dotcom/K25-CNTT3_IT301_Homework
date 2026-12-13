# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | không có | Mỗi thuốc một dòng, rồi Đang lưu <size>/<capacity> ô, đã chép <copies> lần. | Danh sách đang trống |
| 2 | number, string | Nhập mã, tên, số hộp; mã đã có thì cộng số hộp (Đã cộng thêm <mã>: còn <n> hộp), mã mới thì thêm vào cuối (Đã thêm mới ...) | không được nhập rỗng, nhập sai kiểu dữ liệu, số lượng không được nhập số âm |
| 3 | string | In vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã) | Nhập rỗng, sai đinh dạng, không có thuốc này (so sánh <k> mã) |
| 4 | number | Nhập mã và số lượng sau đó in ra thông báo | Nhâp rỗng, sai định dạng, nhập số âm, không bán quá số hộp đang có |
| menu | string/number | Hiển thị menu chức năng và nhập lựa chọn | yêu cầu không hợp lệ vui lòng chọn lại |

## 2. Luồng chương trình

Khởi tạo shelf = make_shelf()

Vòng lặp: Hiển thị menu cho đến khi người dùng chọn (5)thoát

Chọn chức năng:

    Chọn 1:
        Hiển thị mỗi thuốc 1 dòng, số lượng đang lưu, số lượng đã chép
        Nếu danh sách trống thì hiện thông báo

    Chọn 2: 
        Yêu cầu nhập mã, tên, số hộp
        Thành công thì in ra thông tin 
        Nhập sai thông báo lỗi và cho nhập lại

    Chọn 3:
        Yêu cầu nhập mã thuốc
        Thành công thì hiển thị vị trí, tên, số lượng còn lại
        Nhập sai thông báo lỗi và cho nhập lại
        
    Chọn 4:
        Yêu cầu nhập mã thuốc và số lượng
        Thành công thì hiện thông báo và trừ đi số thuốc
        Sl bán lớn hơn sl còn trong kho thì không cho phép bán

    Chọn 5:
        Thoát chương trình

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc: luôn nhỏ hơn 2n. Chia đều cho n lần thêm thì trung bình mỗi lần chỉ chép không đến 2 lần, nên thao tác thêm vào cuối vẫn là O(1) khấu hao

## 4. Tìm theo mã và Big-O

- Số lần so sánh của find: mã ở đầu tốn 1 lần và ở cuối hoặc không có tốn n lần

| Thao tác | Big-O | Lý do |
|---|---|---|
| append (không đổi vùng) | O(1) | Chỉ gán trực tiếp vào ô cuối và tăng size lên 1 |
| append (khi đầy phải đổi vùng) | O(n) | Phải tạo vùng mới gấp đôi và chép toàn bộ n thuốc sang |
| find | O(n) | Duyệt tuần tự từ đầu đến cuối danh sách, xấu nhất kiểm tra cả n mã |
| items | O(n) | Sao chép lần lượt n thuốc thật từ đầu mảng lưu trữ |
