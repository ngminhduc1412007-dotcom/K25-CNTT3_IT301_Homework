# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?
Sau play_first() (ZM001) và next_song(), current đang ở node ZM002. Lệnh prev_song() của mã hiện tại dùng self.current = self.current.next nên dời theo liên kết next sang node ZM003

## 2. Dòng lệnh cần sửa trong prev_song
Kiểm tra biên trước khi dời và đổi dòng self.current = self.current.next thành self.current = self.current.prev

## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?
Lúc đó current đang ở ZM003, mà ZM003.next là None và sau lệnh gán thì self.current trở thành None. Dòng return trở về none nên báo lỗi

## 4. Vì sao phải kiểm tra biên trước khi dời current?
Sau khi current bị gán thành none nên trình phát không còn biết bài đang phát là bài nào nên phải kiểm tra biên trước khi dời để giữ nguyên vị trí current ở bài đầu/cuối nếu không thể đi tiếp

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current
- Đang ở bài cuối: self.current.next is None
- Đang ở bài đầu: self.current.prev is None

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?
Khi trình phát mới mở self.current là none sau đó gọi next_song() ở mã hiện tại sẽ chạy self.current.next và báo lỗi

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?
Hiện tại self.head là None nên self.current thành None, sau đó self.current.value báo lỗi
Cần kiểm tra nếu self.head is None thì trả về danh sách trống trước khi gán self.current = self.head

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?
- Danh sách liên kết đôi: mỗi lần bấm nút chỉ tốn 1 bước O(1) dù có 3 hay 3.000 bài, vì node có sẵn liên kết cả hai chiều
- Nếu là danh sách liên kết đơn: nút bài trước nên phải duyệt lại từ head đến node đứng ngay trước current nên tốn tối đa n - 1 bước O(n)

## Bảng trạng thái (nên điền)

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 | Đã ở bài đầu, không thể lùi |
| next_song() ở ZM003 | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp |
