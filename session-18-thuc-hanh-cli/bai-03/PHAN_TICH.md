# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | str | in danh sách lịch chiếu phim | nhập sai menu phụ, danh sách trống | 
| 2 | str | nhập mã suất, số vé và in thông báo | để trống thông tin, nhập sai định dạng | 
| 3 | str | in các suất có ghế trống xếp theo tiêu chí 1 | danh sách trống | 
| 4 | str | thoát và in thông báo | nhập khác menu | 

## 2. Luồng chương trình

1. Khởi tạo danh sách
2. Vòng lặp: in menu cho đến khi người dùng chọn (4) thoát
3. Lựa chọn:
    Chọn 1: in danh sách lịch chiếu
    Chọn 2: nhập mã suất và số vé sau đó in thông báo
    Chọn 3: in danh sách các suất chiếu trống
    Chọn 4: thoát và in lời chào

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

- Khóa tuple của 3 tiêu chí, giải thích Python so sánh tuple từ trái sang phải, chạy tay tiêu chí 2 trên 6 suất mẫu

## 4. Vì sao reverse=True sai

- Giải thích vì sao (ghế, giờ, phòng) kèm reverse=True làm đảo ngược cả giờ và phòng ở nhóm 42 ghế thành S01 (19:30, P3) -> S06 (19:30, P1) -> S03 (09:15, P2)

## 5. Big-O, sorted và list.sort()

Độ phức tạp sort_shows là O(n log n) và bộ nhớ phụ là O(n); sorted() tạo list mới nên giữ nguyên list gốc, còn list.sort() sửa trực tiếp trên list cũ và trả None