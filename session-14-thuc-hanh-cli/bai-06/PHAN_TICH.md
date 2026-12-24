# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | Không nhập thêm (chọn "1") | Danh sách dạng "SKU1 xSL1, SKU2 xSL2" theo thứ tự thêm lần đầu (hoặc "Giỏ hàng trống.") | Không có |
| 2. Thêm sản phẩm | Chuỗi dạng "SKU xSỐ" (str) | "Giỏ có <SKU> x<SL mới>." (cộng dồn nếu trùng, giữ vị trí cũ) | Sai dạng (thiếu x, SKU < 4 hoặc > 10 ký tự, có ký tự lạ, SL <= 0 hoặc > 50, thập phân, rỗng): "Lỗi: Dòng sản phẩm sai dạng: <dòng>". Vượt 50: "Lỗi: Mỗi sản phẩm tối đa 50 cái: <SKU>" |
| 3. Bỏ sản phẩm | Chuỗi mã SKU (str, không phân biệt hoa thường) | "Đã bỏ <SL> sản phẩm." | Không tồn tại trong giỏ: "Lỗi: Giỏ không có <SKU>" |
| 4. Dán nhiều dòng từ bảng tính | Chuỗi nhiều dòng cách nhau dấu ";" (str) | "Đã gộp <số dòng> dòng. Giỏ có <số SP> sản phẩm." | Nếu có bất kỳ dòng sai dạng hoặc tổng SL vượt 50: in "Lỗi: ..." và giữ nguyên giỏ như trước khi dán |
| 5. Đo bộ nhớ list, set, dict | Không nhập thêm (chọn "5") | Bảng 4 cột với n = 1000, 10000, 100000 | Không có |
| 6. Thoát | Chọn "6" (hoặc nhập sai 1-6) | "Đã lưu giỏ hàng. Tạm biệt!" | Nhập sai lựa chọn (vd "0"): "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6." |

## 2. Luồng chương trình

1. Khởi tạo giỏ hàng mặc định cart = {"SRM0101": 2, "TONER22": 1}.
2. Lặp vô hạn: gọi show_menu() rồi đọc lựa chọn từ người dùng.
3. Rẽ nhánh theo lựa chọn:
   - "1": duyệt cart.items() nối chuỗi hiển thị giỏ.
   - "2": đọc chuỗi sản phẩm, gọi add_item(cart, text) (gọi parse_line để chuẩn hoá và kiểm tra định dạng, cộng dồn nếu có sẵn, kiểm tra <= 50), bắt ValueError để in "Lỗi: ...".
   - "3": đọc mã SKU, gọi remove_item(cart, sku_text), bắt ValueError nếu không có trong giỏ.
   - "4": đọc chuỗi dán nhiều dòng, gọi merge_lines(cart, pasted): tách theo ";", kiểm tra hợp lệ toàn bộ dòng và tổng số lượng trước rồi mới ghi vào cart.
   - "5": gọi memory_report((1000, 10000, 100000)) và in bảng 4 cột.
   - "6": in lời chào tạm biệt và break khỏi vòng lặp.
   - Khác 1-6: báo lựa chọn không hợp lệ và lặp lại.

## 3. Số đo bộ nhớ trên máy của bạn

(Đo trên Python 3.9.13)

| n | list (byte) | set (byte) | dict (byte) |
|---|---|---|---|
| 1000 | 8856 | 32984 | 36960 |
| 10000 | 85176 | 524504 | 295000 |
| 100000 | 800984 | 4194520 | 5242968 |

Nhận xét tỉ lệ so với list:
- Với n = 1000: set gấp khoảng 3,72 lần list; dict gấp khoảng 4,17 lần list.
- Với n = 10000: set gấp khoảng 6,16 lần list; dict gấp khoảng 3,46 lần list.
- Với n = 100000: set gấp khoảng 5,24 lần list; dict gấp khoảng 6,55 lần list.

## 4. Dict so với list các cặp

- Khi dùng dict (SKU -> số lượng): tra cứu xem SKU đã có hay chưa và cộng dồn số lượng tốn O(1) trung bình nhờ bảng băm. Đồng thời từ Python 3.7 trở lên, dict bảo toàn thứ tự thêm khóa lần đầu và khi cập nhật lại giá trị cho khóa cũ thì vị trí của khóa vẫn giữ nguyên.
- Khi dùng list các cặp [[SKU, số lượng], ...]: mỗi lần thêm một sản phẩm phải duyệt tuyến tính O(n) để kiểm tra SKU đã tồn tại chưa; với 100.000 lần thêm vào giỏ 20.000 sản phẩm sẽ tốn O(n * m) rất chậm (vài giây đến hàng chục giây).

## 5. Đánh đổi bộ nhớ và tốc độ

Việc đổi bộ nhớ lấy tốc độ ở bài toán này hoàn toàn đáng giá: với 100.000 SKU, dict chỉ tốn thêm khoảng 4,4 MB so với list (5,24 MB so với 0,80 MB) — rất nhỏ so với RAM máy chủ/thiết bị hiện nay, nhưng giúp giảm thời gian gộp 100.000 dòng từ nhiều giây xuống dưới 2 giây (O(1) mỗi thao tác).
