# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn của mã hiện tại
- chia 6 chuyến thành 2 nửa trái và phải sau đó trộn cuối cùng của mã cũ ra [FT103, FT101, FT110, FT105, FT108, FT102] (vì cả 250 == 250 và 290 == 290 đều lấy bên phải trước)

## 2. Lần trộn đưa FT103 lên trước
Ở lần trộn cuối cùng (giữa nửa trái và nửa phải), phép so sánh key(left[0]) < key(right[0]) (250 < 250 → False) đã đưa FT103 lên trước FT101

## 3. Tính ổn định và dấu so sánh
Thuật toán sắp xếp ổn định giữ nguyên thứ tự ban đầu của các phần tử có khóa bằng nhau. Khi trộn, nếu bằng khóa thì bắt buộc lấy bên trái trước (dùng <=)

## 4. Vì sao lỗi không lộ khi giá khác nhau
Vì không bao giờ xảy ra key(left[i]) == key(right[j]), nên < và <= cho kết quả y hệt nhau

## 5. Lát cắt với k âm và cách sửa
ranked[:-1] lấy 5 phần tử đầu (chỉ bỏ phần tử cuối); ranked[:0] cho []; sửa bằng if k <= 0: return []

## 6. Dùng sorted thay thế
sorted() của Python dùng thuật toán Timsort có tính ổn định, nên vẫn giữ đúng quy định cùng giá thì chuyến sớm đứng trước

## 7. Độ phức tạp và ý tưởng khi k nhỏ
cheapest tốn thời gian O(n log n) và bộ nhớ phụ tốn O(n). Khi k rất nhỏ và n lớn có thể chỉ chọn k phần tử nhỏ nhất hoặc duyệt để chọn thay vì sắp xếp cả n chuyến

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| cheapest(trips, 0) | [] | [] |
| cheapest(trips, 10) (với 6 chuyến) | ['FT101', 'FT103', 'FT110', 'FT108', 'FT105', 'FT102'] | ['FT101', 'FT103', 'FT110', 'FT108', 'FT105', 'FT102'] |
| cheapest([], 3) | [] | [] |
| cheapest([("06:00", 200, "A"), ("07:00", 200, "B"), ("08:00", 200, "C")], 3) | ['A', 'B', 'C'] | ['A', 'B', 'C'] |