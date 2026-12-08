# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3)

| Tầng (years) | Giá trị trả về | Lãi được tính trên |
|---|---|---|
| 1 | 10.600.000đ | principal |
| 2 | 11.200.000đ | principal |
| 3 | 11.800.000đ | principal |

Vì sao năm 1 vẫn đúng: Vì ở năm đầu số dư là tiền gốc gửi vào nên cách tính sai vẫn cho kết quả đúng

## 2. Phần ghép đúng
Lấy số dư năm trước làm gốc để tính lãi năm hiện tại

## 3. years = 0 và cơ sở đúng
Khi gọi balance_after(10000000, 6, 0) trên code hiện tại, điều kiện kiểm tra years == 1 bị bỏ qua nên các bước tiếp theo đi dần về số âm cho tới khi tràn stack

## 4. Chạy tay history(10000000, 6, 2)
years = 0 trả về 10.000.000
years = 1 nhận giá trị từ years = 0 sau đó .append để thêm phần tử mà khi .append chỉ sửa list tại chỗ và trả về giá trị none nên years = 1 trả về none
year = 2 nhận giá trị none từ years = 1 thì không thể tiếp tục và trả về lỗi

## 5. history sau khi sửa; số lời 
Để sửa lỗi .append trả về giá trị none thì tách nhỏ phần tính ra, lưu kết quả đệ quy vào 1 biến mới rồi append và return. Cách có gọi lại balance_after từ tầng 1 đến n. Các làm tối ưu hơn sẽ là khi nhận về danh sách của n - 1 năm trước thì chỉ cần lấy số cuối để tính lãi và cộng dồn vào năm n


## 6. Làm tròn từng năm và làm tròn ở cuối

| Số tiền | Lãi suất | Số năm | Làm tròn từng năm | Làm tròn ở cuối |
|---|---|---|---|---|
| 999 | 7% | 2 | 1142 | 1143 |

Nếu làm tròn 1 lần luôn thì phần số lẻ bị cắt bỏ ở mỗi năm vẫn sẽ được tiếp tục tính lãi cho các năm sau gây sai lệch số dư
