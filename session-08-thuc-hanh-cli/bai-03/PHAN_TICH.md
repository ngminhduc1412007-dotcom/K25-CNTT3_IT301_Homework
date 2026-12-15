# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | string/number | (menu phụ): toàn bộ (to_text và Tổng: <n> khách) hoặc một trang 3 khách từ vị trí người dùng nhập | Lựa chọn không hợp lệ,  vị trí sai, danh sách trống |
| 2 | string | Đã nhận cọc của ... , vị trí n | Mã khách phải có dạng KH và 3 chữ số / Khách đã có trong danh sách |
| 3 | string | Đã chèn <MÃ> vào vị trí <k> | Mã sai/trùng, vị trí phải là số nguyên |
| 4 | string | Đã hủy suất của <MÃ> (vị trí <k>). | Danh sách đặt cọc đang trống, vị trí phải là số nguyên |
| menu | string/number | Trả lời cảm ơn và thoát chương trình | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5 |


## 2. Luồng chương trình
Khởi tạo customers = make_list()

Vòng lặp: Hiển thị menu đến khi người dùng chọn thoát(5)

    Chọn 1: hiển thị menu phụ (1: xem toàn bộ; 2: nhập vị trí bắt đầu xem trang 3 khách)

    Chọn 2: nhập mã khách, gọi deposit để thêm vào cuối danh sách

    Chọn 3: nhập mã khách và vị trí ưu tiên, gọi prioritize để chèn vào vị trí 1..n+1

    Chọn 4: nhập vị trí hủy, gọi cancel_at để xóa khỏi danh sách

    Chọn 5: in "Đã lưu danh sách đặt cọc. Tạm biệt!" và thoát vòng lặp


## 3. Sơ đồ con trỏ khi chèn, hủy
- Chèn vị trí đầu: new_node.next = head; head = new_node (nếu rỗng thì tail = new_node)
- Chèn giữa: duyệt đến prev (k - 1), gán new_node.next = prev.next; prev.next = new_node (head, tail giữ nguyên)
- Chèn vị trí cuối: tail.next = new_node; new_node.next = None; tail = new_node
- Hủy vị trí cuối: duyệt đến prev (n - 1), gán prev.next = None; lùi tail = prev (nếu chỉ có 1 node thì head = tail = None)

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| get | k node (đến chỉ số k - 1) | O(n) |
| insert_at | k - 1 node (đến node đứng trước) | O(n) (đầu/cuối là O(1)) |
| remove_at | k - 1 node (đến node đứng trước) | O(n) (đầu là O(1)) |
| page | k + tối đa 3 node | O(n) |

## 5. So với list Python
Khi chèn vào vị trí 1 (đầu danh sách):
- Danh sách liên kết đơn chỉ đổi 2 con trỏ (new_node.next = head; head = new_node), không dời phần tử nào nên tốn O(1)
- List Python phải dời toàn bộ n phần tử sang phải 1 ô (và có thể phải cấp phát lại vùng nhớ khi đầy) nên tốn O(n)
