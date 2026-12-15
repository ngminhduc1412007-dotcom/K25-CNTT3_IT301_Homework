# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Nguyễn Minh Đức  Mã sinh viên: B25DTCN159

Quyết định: **giữ** (đúng ở mọi trường hợp biên, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết, kết quả của test đó với bản của AI (xanh hay đỏ, dòng thông báo của pytest) và với bản em đã sửa.

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Hai mã trùng đứng liền nhau và mã ở cuối | test_em_remove_all_lien_nhau_va_tail | AttributeError: 'NoneType' object has no attribute 'next' | sửa | đặt prev = prev.next vào nhánh else và cập nhật board.tail = prev sau vòng lặp | Xanh |
| `count_with_prefix` | Không khớp mã nào, khớp tất cả, prefix = "" | test_em_count_with_prefix_bien | Xanh | giữ | Không có lỗi, giữ nguyên | Xanh |
| `oldest` | Bảng tin rỗng | test_em_oldest_rong | AttributeError: 'NoneType' object has no attribute 'value' | sửa | thêm if board.tail is None: return None trước khi đọc .value | Xanh |

Kết quả cuối cùng của `python -m pytest -q test_ai_bang_tin.py  : 7/7 test hoàn thành

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Vì 4 test AI viết sẵn chỉ kiểm tra các trường hợp thông thường nên đã bỏ sót các trường hợp biên như xóa hai mã trùng liền nhau, xóa phần tử cuối và gọi oldest trên bảng tin rỗng

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Kiểm tra lỗi các hàm trong ai_bang_tin.py và viết test biên bổ sung vào test_ai_bang_tin.py
- Chỗ không đồng ý và bằng chứng: Bản AI ban đầu tự nhận "chạy test_ai_bang_tin.py đều xanh" nhưng khi chạy test biên em viết thêm thì remove_all lỗi AttributeError khi xóa hai mã liền nhau hoặc mã ở cuối (test_em_remove_all_lien_nhau_va_tail), còn oldest lỗi AttributeError khi bảng tin rỗng (test_em_oldest_rong)
