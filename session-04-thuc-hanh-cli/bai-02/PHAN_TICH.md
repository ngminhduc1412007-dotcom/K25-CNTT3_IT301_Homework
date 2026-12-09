# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | number | yêu cầu nhập tiền gửi, lãi suất và in thông báo | báo lỗi sai định dạng, ngoài khoảng |
| 2 | number | yêu cầu nhập số tháng và in thông báo | chưa nhập chức năng 1, số tháng sai |
| 3 | number | yêu cầu nhập số tiền mục tiêu và in thông báo | chưa nhập chức năng 1, số tiền mục tiêu âm, lãi suất âm, sai định dạng |
| 4 | number | yêu cầu nhập số năm và in thông báo | chưa nhập chức năng 1, số năm sai, sai định dạng |
| menu | number | yêu cầu nhập số chọn chức năng và hiển thị chức năng | lựa chọn sai, vui lòng chọn lại |


## 2. Luồng chương trình

Khởi tạo principal = None, rate_bp = None

Vòng lặp: in menu cho đến khi người dùng chọn (5) thoát và đọc lựa chọn:

    Chọn 1: đọc và kiểm tra tiền gửi, lãi suất; hợp lệ mới cập nhật principal, rate_bp
    Chọn 2, 3, 4: kiểm tra nếu principal is None thì báo Chưa nhập tiền gửi và lãi suất (chức năng 1) và quay lại menu; ngược lại đọc tham số, gọi hàm tính và in kết quả
    Chọn 5: in cảm ơn và thoát vòng lặp

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | Số tháng = 0 trả về principal | Tính số dư tháng months - 1 rồi cộng thêm lãi 1 tháng | Mỗi bước giảm months đi 1 nên chắc chắn về 0 |
| months_to_reach | principal >= target trả về months nếu lãi tháng = 0 hoặc months >= 600 thì báo lỗi | Cộng lãi 1 tháng vào số dư, tăng months lên 1 rồi gọi tiếp | Lãi = 0 dừng ngay và ngược lại months tăng dần và bị chặn ở 600 |
| yearly_table | Số năm = 0 trả về list rỗng | Lấy bảng của years - 1 năm trước, tính tiếp 12 tháng cho năm mới rồi thêm vào cuối | Mỗi bước giảm years đi 1 nên chắc chắn về 0 |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

- months_to_reach gọi được tối đa từ months = 0 đến months = 600 
- Giới hạn độ sâu đệ quy ở mức 1k tấng thì sẽ chặn ở months = 600 để đảm bảo dừng trước 1k tránh lỗi khi mục tiêu quá cao hoặc lãi quá nhỏ