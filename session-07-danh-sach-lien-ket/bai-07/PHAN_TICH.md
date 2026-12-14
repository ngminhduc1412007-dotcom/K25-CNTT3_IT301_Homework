# Phân tích lỗi: gộp danh sách phát được chia sẻ

## 1. Hình vẽ hai danh sách sau lệnh target.tail.next = source.head

Danh sách của tôi (mine):     ZM001  ->  ZM002  ->  ZM003  --
                                                            |
                                                            V
Danh sách của bạn (shared):  ---------------------------- ZM003  ->  ZM004  ->  ZM005  ->  None

Node ZM003 thứ 2, ZM004, ZM005 vẫn là các node gốc của shared và hiện cả mine và shared dùng chung

## 2. Vì sao ZM006 xuất hiện trong danh sách của tôi?

Vì phần đuôi của mine đang trỏ thẳng vào shared nên khi có thay đổi thì cả 2 đều sẽ cùng thay đổi nên sau khi bạn bè gọi shared.add_last("ZM006"), bài ZM006 xuất hiện trong danh sách của tôi


## 3. mine.tail trỏ tới đâu sau lệnh nối? Gọi mine.add_last("ZM007") thì hai danh sách ra sao?

Lệnh nối cũ không cập nhật tail nên tail của mine vẫn trỏ vào node ZM003 nên nếu gọi add_last thì hàm sẽ gắn ZM007 vào và làm mất ZM003 thứ 2 khỏi mine còn shared vẫn giữ nguyên


## 4. Cách đưa từng bài của source vào target để hai danh sách độc lập

Duyệt từng node current từ source.head đến hết, rồi gọi hàm thêm vào cuối
Phương thức add_last có sẵn của Playlist sẽ tự tạo một Node mới cho target đồng thời tự cập nhật đúng head, tail và size


## 5. Cách kiểm tra bài đã có; khi nào tăng biến đếm

Gọi target.find(current.value): nếu trả về None thì mới gọi hàm thêm vào cuối và tăng biến đếm lên += 1


## 6. Vì sao target rỗng báo AttributeError? Cách mới có cần xử lý riêng không?

Khi target rỗng, target.tail là None, nên lệnh target.tail.next thực chất là None.next nên báo lỗi
Cách mới không cần xử lý riêng bởi vì hàm thêm vào cuối đã có sẵn các nhánh để gán head và tail cho node đầu tiên


## 7. Chi phí của cách làm đúng theo n và m; phần tốn nhất

Với n số bài ban đầu thì mỗi lần duyệt qua 1 bài của source k lần phải gọi hàm find duyệt từ đầu mất tối đa n + k bước và phần tốn thời gian nhất chính là phần gọi hàm find ở mỗi loop


## 8. Khi nào nối thẳng hai danh sách là chấp nhận được?

Chấp nhận được khi không cần lọc trùng và không cần giữ source độc lập sau khi gộp
Điều kiện đi kèm:
    Nếu target rỗng thì gán target.head = source.head và luôn cập nhật target.tail = source.tail
    Làm rỗng source sau khi nối để không còn hai danh sách dùng chung node