# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | không có | in danh sách sách và tổng số sách | kho sách đang trống |
| 2 | string, integer | nhập mã, nhập tên, nhập số lượng | không được để trống, sai kiểu dữ liệu nhập |
| 3 | string, integer | Nhập mã và số sách muốn bán | không có sách, sai kiểu dữ liệu hoặc hết sách |
| 4 | không có | in tối đa 3 đầu sách tồn nhiều nhất | kho rỗng hoặc có ít/nhiều hơn 3 đầu sách |
| Menu | integer | nhập lựa chọn chức năng | lựa chọn không hợp lệ |

## 2. Luồng chương trình

Khởi tạo danh sách kho sách từ make_books(). 

Vòng lặp: in menu và đọc lựa chọn cho đến khi người dùng chọn (5) thoát 

Chọn 1: 
    Nếu kho rỗng: thông báo kho sách đang trống 
    Nếu kho có sách: in danh sách từng đầu sách kèm số thứ tự và dòng tổng (số đầu sách, tổng số cuốn, tổng trị giá)

Chọn 2:
      Yêu cầu người dùng nhập mã sách
      Nếu mã đã có trong kho:
          In tên sách và số lượng tồn hiện tại
          Yêu cầu nhập số lượng nhập thêm (kiểm tra số nguyên dương)
          Hợp lệ thì cộng dồn vào tồn kho và in tồn mới; sai thì báo lỗi, giữ nguyên kho
      Nếu mã chưa có trong kho:
          Yêu cầu nhập tên sách (kiểm tra không được rỗng)
          Yêu cầu nhập giá bán (kiểm tra số nguyên dương)
          Yêu cầu nhập số lượng nhập (kiểm tra số nguyên dương)
          Thỏa mãn các điều kiện thì thêm đầu sách mới vào cuối kho; sai thì báo lỗi, giữ nguyên kho
  
  Chọn 3:
      Yêu cầu người dùng nhập mã sách và số lượng cần bán
      Kiểm tra mã có tồn tại trong kho, số lượng là số nguyên dương và không vượt quá số tồn
      Hợp lệ thì trừ số tồn và in số cuốn còn lại; sai thì báo lỗi tương ứng, giữ nguyên kho
  
  Chọn 4:
      Nếu kho rỗng: thông báo kho sách đang trống
      Nếu kho có sách: lấy tối đa 3 đầu sách tồn nhiều nhất (tồn bằng nhau giữ nguyên thứ tự trong kho, không làm đổi thứ tự kho gốc) và in ra màn hình
  
  Chọn 5: in thông báo đóng sổ kho và thoát chương trình (thoát vòng lặp)
  
  Lựa chọn khác: in thông báo lựa chọn không hợp lệ và quay lại menu

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Không sắp xếp thẳng trên danh sách kho vì nếu làm vậy danh sách gốc sẽ bị đảo lộ thứ tự 
Nên tạo 1 danh sách mới dài n phần tử và có chứa dữ liệu của danh sách gốc để thay đổi thứ tự trên danh sách mới tránh làm đảo lộn thứ tự trên danh sách gốc khi đó bộ nhớ phụ là O(n)

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1 | O(n) | duyệt qua toàn bộ n sách để hiển thị |
| 2 | O(n) | phải tìm kiếm tuần tự theo mã để tìm trùng lặp |
| 3 | O(n) | phải duyệt qua n sách để tìm mã |
| 3 | O(1) | bán 1 đầu sách |
| 4 | O(n log n) | phải tạo thêm 1 danh sách mới, sắp xếp danh sách mới và lấy 3 phần tử đầu |