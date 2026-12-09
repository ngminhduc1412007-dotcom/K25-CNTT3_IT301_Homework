# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | none | lịch sử hóa đơn kèm điểm và hạng thành viên | danh sách đang trống |
| 2 | number | yêu cầu nhập số tiền của hóa đơn, thông báo thành công và in điểm mới | sai định dạng, dưới 10k thì không cộng điểm |
| 3 | number | yêu cầu nhập ngưỡng tiền cần tra cứu và hiển thị ngưỡng có bao nhiêu hóa đơn | sai định dạng, nhập ngưỡng cao quá hoặc không phải số nguyên dương |
| 4 | none | in ra hóa đơn có số tiền lớn nhất | danh sách đang trống |
| 5 | string | nhập lựa chọn chức năng từ 1 - 5 | lựa chọn không hợp lệ, vui lòng chọn lại từ 1 - 5 |

## 2. Luồng chương trình
Khởi tạo bills = make_bills()

Vòng lặp (while): Hiển thị menu cho đến khi người dùng chọn (5) thoát, thông báo và cho chọn lại nếu chọn sai chức năng

    Chọn 1: 
        In ra lịch sử hóa đơn kèm điểm và hạn thành viên 
        Nếu không có thông tin hoặc danh sách rỗng thì in ra thông báo lỗi

    Chọn 2:
        Người dùng nhập số tiền của hóa đơn
        Hệ thống tự tính điểm mới dựa trên số tiền của hóa đơn
        In ra thông báo thành công kèm điểm mới
        Nếu nhập sai định dạng thì thông báo lỗi, số tiền nhập dưới 10k thì điểm thêm sẽ là 0

    Chọn 3: 
        Người dùng nhập ngưỡng muốn tra cứu hóa đơn
        Hiển thị ở ngưỡng có bao nhiêu hóa đơn
        Nếu nhập sai định dạng, nhập ngưỡng cao quá hoặc không phải số nguyên dương thì thông báo lỗi

    Chọn 4:
        In ra hóa đơn có số tiền lớn nhất
        Nếu không có thông tin hoặc danh sách rỗng thì in ra thông báo lỗi

    Chọn 5: 
        Thông báo thoát và dừng chương trình

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | bills rỗng thì trả về 0 | tính điểm của tờ đầu tiên rồi cộng với tổng điểm của xấp còn lại | mỗi lần rút bỏ đi 1 tờ đầu, xấp hóa đơn ít dần rồi hết |
| count_big | khi bills rỗng thì trả về 0 | xem tờ đầu tiên có đủ ngưỡng không rồi cộng với số tờ ở xấp còn lại | mỗi lần rút 1 bill thì số hóa đơn bills ít dần rồi hết |
| largest | bills rỗng thì trả none / khi chỉ còn 1 bill thì chính nó là lớn nhất | tìm số lớn nhất trong bills rồi so sánh với bill đầu tiên để lấy số lớn hơn | mỗi lần rút bở 1 bill đầu tiên thì bills ít dần cho đến khi còn lại 1 rồi dừng |

Chuỗi lời gọi của total_points([45000, 120000, 59000]): 
- Rút từng tờ bill từ trên xuống dưới tới khi hết bills
- Cộng dồn từ dưới lên

## 4. Hội viên có 5.000 hóa đơn

- Chương trình sẽ sập và báo lỗi
- Vì với 5k hóa đơn hàm phải gọi lồng nhau 5k tầng gây vượt quá giới hạn độ sau đệ quy 