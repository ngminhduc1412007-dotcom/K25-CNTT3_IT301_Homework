# Phân tích và thiết kế: định dạng số tiền trên biên lai

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `format_money` | number | chuỗi có dấu ngăn cách 3 mỗi chữ số | số < 1000, sai định dạng |
| `receipt_line` | string, number | thông báo chuyển tiền | thừa dấu cách ở 2 đầu, sai định dạng, chuyển tiền không thành công |

## 2. Ba câu hỏi kiểm tra cho 
- trường hợp cơ sở là gì?
khi số tiền < 1000 thì không cần dấu "." chỉ cần đổi thành string và trả về kết quả
- phần ghép từ kết quả nhỏ hơn ra sao?
gọi lại chính hàm đó để định dạng phần đầu rồi thêm dấu "." để nối với 3 chữ số đã đệm đủ số 0
- mỗi lần gọi tiến về cơ sở thế nào?
mỗi lần gọi đệ quy chia nguyên cho 1000 nên số tiền nhỏ đi và giảm bé hơn 1000 để dừng lại

## 3. Chạy tay format_money(1005000)

| Lời gọi | amount | Phần đầu | Ba chữ số cuối | Trả về |
|---|---|---|---|---|
| 1 | 1005000 | 1005 | 000 | "1.005.000" |
| 2 | 1005 | 1 | 005 | "1.005" |
| 3 | 1 | cơ sở | 1 | "1" |

Bước làm cách viết nhanh ra 1.5.0: do đổi thẳng số sau khi chia 1000 sang string mà quên đệm số 0 ở đầu nên 5 giữ nguyên là "5" và 0 thành "0" nên ghép thành 1.5.0

## 4. Xử lý số âm ở đâu
Nên xử lý số âm trước khi đệ quy vì mọi số âm đều < 1000 nếu để ở cơ sở thì bài toán sẽ dừng và trả về chuỗi với số âm mà không có dấu "." và vì chia lấy dư trên số âm sẽ cho kết quả sai lệch

## 5. Số lời gọi với số có d chữ số
Mỗi lần đệ quy thì cắt bớt 3 số cuối bằng cách chia cho 1000 nên một số có d chữ số chỉ cần d / 3 lần gọi 
Python không cho phép gọi đệ quy đến 1000 lần nên không lo bị RecursionError

## 6. Độ phức tạp
Theo chữ số d: O(d) số lần đệ quy là d/3 và thao tác ghép chuỗi tỉ lệ thuận với số chữ số d
Theo giá trị n của số tiền: O(log n) vì mỗi lần gọi giá trị n giảm 1000 lần
Đều đúng vì d và log n tỉ lệ thuận với nhau và cùng 1 độ phức tạp
