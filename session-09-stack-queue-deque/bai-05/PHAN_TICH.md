# Phân tích lỗi: chồng phiếu xuất kho cài bằng chuỗi nút

## 1. Chuỗi nút sau ba lần push; head sau lần pop đầu

head -> PX03 -> PX02 -> PX01 -> None   (size = 3)
- Sau lần pop đầu tiên head vẫn trỏ ở PX03 nên các lần pop sau vẫn sẽ là PX03

## 2. Sửa pop; thứ tự các dòng

- 2 dòng thêm vào là:
self.head = self.head.next
self._size -= 1
- Nếu đổi thứ tự đọc giá trị và chuyển head thì sẽ gây ra đọc nhầm giá trị của node 2 thay vì node đỉnh và nếu chỉ có 1 node sẽ gây ra lỗi

## 3. Nút PX03 cũ sau khi sửa

- Sau khi sửa pop head đang trỏ tới PX02 nên không còn biến nào tham chiếu tới node cũ nên python sẽ tự động thu hồi vùng nhớ của node đó 

## 4. peek trả None

- peek trả none là sai vì nếu rỗng thì phải báo lỗi index
- tình huống gây lỗi: khi xử lý ghép chuỗi thì sẽ bị lỗi do không ghép được string với none hoặc hiển thị none làm nhân viên hiểu nhầm

## 5. Big-O; vì sao cần _size

- push, popm size đều có độ phức tạp là O(1)
- cần _size để size() trả về số phiếu ngay nếu không sẽ phải duyệt lại từ đầu đến hết chuỗi làm tăng độ phức tạp

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Chồng 1 phiếu: push("A"), pop() | Trả về "A", is_empty() = True, size() = 0 | Trả về "A", is_empty() = True, size() = 0 |
| pop() trên chồng rỗng | Báo IndexError: ngăn xếp rỗng | Báo IndexError: ngăn xếp rỗng |
| push("X") sau khi pop hết | size() = 1, peek() = "X", pop() = "X" | size() = 1, peek() = "X", pop() = "X" |
| peek() hai lần liên tiếp | Cả 2 lần trả cùng mã đỉnh, size() không đổi | Cả 2 lần trả cùng mã đỉnh, size() không đổi |
