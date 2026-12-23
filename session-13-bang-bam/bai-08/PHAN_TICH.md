# Phân tích lỗi: bộ nhớ đệm báo giá

## 1. Chạy tay kịch bản (mã hiện tại)

| Lần hỏi | Khóa | Gọi dịch vụ? | _cache sau lần hỏi |
|---|---|---|---|
| quote(5.2, "Bike") | 5 | Có | {5: 35400} |
| quote(5.2, "Car") | 5 | Không | {5: 35400} |
| quote(5.8, "Bike") | 5 | Không | {5: 35400} |
| quote(5.24, "Bike") | 5 | Không | {5: 35400} |

## 2. Khóa thiếu loại xe; vì sao không dùng list

- Giá Car 5,2 km trả về giá của Bike vì khóa cũ chỉ dùng int(distance_km), thiếu thông tin loại xe. Hai yêu cầu khác loại xe nhưng cùng phần nguyên quãng đường dùng chung một khóa 5 nên Car lấy nhầm giá đã lưu của Bike
- Không dùng list làm khóa dict được vì list là kiểu dữ liệu có thể thay đổi, không tính được giá trị băm. Phải dùng tuple vì tuple không thể thay đổi nên làm khóa dict được

## 3. int hay round

- int(distance_km) cắt bỏ toàn bộ phần thập phân: cả 5.2, 5.24, 5.8 và 5.25 đều cho khóa 5 nên tất cả trùng nhau
- round(distance_km, 1) làm tròn tới 0,1 km: 5.2 và 5.24 cho 5.2 còn 5.8 cho 5.8 thì khác khóa và 5.25 cho 5.2 do làm tròn

## 4. Gọi dịch vụ với quãng đường nào

Nếu gọi dịch vụ với quãng đường gốc distance_km thay vì quãng đường đã làm tròn, giá lưu trong bộ nhớ đệm sẽ phụ thuộc vào thứ tự khách hỏi giá đầu tiên cho cùng một khóa

## 5. clear và clear()

- self._cache.clear chỉ là biểu thức tham chiếu tới tên phương thức clear của dict chứ không thực thi lời gọi hàm, nên Python vẫn coi là câu lệnh hợp lệ và không báo lỗi, nhưng bộ nhớ đệm không hề bị xoá
- Sửa lại bằng cách thêm cặp dấu ngoặc tròn: self._cache.clear()

## 6. Số lần gọi dịch vụ, thời gian tiết kiệm

- Sau khi sửa, kịch bản gọi dịch vụ tổng cộng 4 lần: 3 lần ở giai đoạn giờ thường và 1 lần sau reset() ở giờ cao điểm
- Nếu không có bộ nhớ đệm, kịch bản phải gọi dịch vụ 1005 lần tức bộ nhớ đệm đã tránh được 1001 lần gọi dư thừa
- Với 300 ms mỗi lần gọi dịch vụ, bộ nhớ đệm tiết kiệm được: 1001 * 300 ms = 300.300 ms 

## 7. Kích thước bộ nhớ đệm

- Bộ nhớ đệm có giới hạn nếu quãng đường nằm trong phạm vi thực tế và được làm tròn tới 0,1 km. Với quãng đường từ 0,1 đến 50,0 km và 2 loại xe, số khóa tối đa là 500 * 2 = 1.000 khóa
- Bộ nhớ đệm không đáng dùng khi các yêu cầu hầu như không lặp lại, hệ số giá thay đổi liên tục khiến phải reset liên tiếp, hoặc không gian khóa quá lớn làm tốn nhiều bộ nhớ

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| quote(5.2, "Bike") rồi quote(5.2, "Car") | Hai loại xe khác khóa, trả 35400 và 90700 | Đạt (35400 và 90700) |
| quote(5.2, "Bike") rồi quote(5.24, "Bike") | Cùng khóa (5.2, "Bike"), trả 35400 và chỉ gọi dịch vụ 1 lần | Đạt (35400, calls = 1) |
| quote(5.2, "Car"), đổi surge = 1.5, gọi reset(), hỏi lại quote(5.2, "Car") | Xoá giá cũ, trả 136100, size() = 1 | Đạt (136100, size = 1) |
| quote(5.2, "Car"), đổi surge = 1.5, không gọi reset(), hỏi lại quote(5.2, "Car") | Bộ nhớ đệm vẫn trả giá cũ 90700 vì chưa reset() | Đạt (90700) |
| Lặp 1.000 lần quote(5.2, "Car") | Chỉ gọi dịch vụ 1 lần cho khóa (5.2, "Car"), trả 90700 | Đạt (calls = 1, 90700) |
