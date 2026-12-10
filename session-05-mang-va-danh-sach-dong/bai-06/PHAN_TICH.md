# Phân tích lỗi: chèn điểm dừng vào lộ trình

## 1. Chạy tay chèn "Chợ Lớn" (mã hiện tại)

| Vòng (j) | Lệnh gán | _data sau vòng |
|---|---|---|
| 1 | _data[2] = _data[1] | ['Đón khách', 'Bến Thành', 'Bến Thành', None] |
| 2 | _data[3] = _data[2] | ['Đón khách', 'Bến Thành', 'Bến Thành', 'Bến Thành'] |

Vòng làm mất "Sân bay": Ngay ở vòng j = 1 bởi vì vị trí bị đè 

## 2. Vòng dịch đúng chiều; chạy tay lại

for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1

sau khi sửa thì số lần dịch sẽ là 2

## 3. Vì sao lần chèn thứ hai báo IndexError

Vì sau lần chèn thứ nhất thì capacity và size là 4 khiến bộ nhớ đã đầy
Khi chèn lần thứ 2 hàm insert không kiểm tra lại để resize để xin thêm bộ nhớ khiến bộ nhớ bị đầy nên python báo lỗi 

## 4. Chỉ số âm

Hiện tại chưa có trường hợp xử lý số âm nên với index = -1 truy cập sai vị trí gây hỏng dữ liệu và index vị trí
Theo đặc tả index = -1 phải là vị trí index 3 và index = -99 phải là vị trí index 0

## 5. Số tham chiếu phải dịch; Big-O

| Chèn vào | Số tham chiếu dịch |
|---|---|
| 0 | 6 |
| 2 | 4 |
| len(6) | 0 |

Big O trong trường hợp xấu nhất sẽ là O(n) vì phải dịch chuyển vị trí của n phần tử để chèn vào đầu hoặc giữa còn trường hợp tốt nhất là O(1) vì chỉ cần chèn thêm 1 phần tử

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Lộ trình rỗng: Route(), insert(0, "A") | ['A'] | ['A'] |
| Chèn khi đầy: ['A', 'B'], insert(0, "X"), insert(0, "Y") | ['Y', 'X', 'A', 'B'] | ['Y', 'X', 'A', 'B'] |
| Chỉ số âm: ['A', 'B', 'C'], insert(-1, "X"), insert(-99, "Y") | ['Y', 'A', 'B', 'X', 'C'] | ['Y', 'A', 'B', 'X', 'C'] |
| Chỉ số vượt: ['A', 'B'], insert(99, "Z") | ['A', 'B', 'Z'] | ['A', 'B', 'Z'] |
