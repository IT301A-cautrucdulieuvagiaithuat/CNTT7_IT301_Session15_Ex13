# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices`: danh sách giá; `k`: số nguyên từ 1 đến `len(prices)` | Giá thấp thứ `k` | `ValueError` nếu `k` ngoài phạm vi |
| `kth_cheapest_v2` | `prices`: danh sách giá; `k`: số nguyên từ 1 đến `len(prices)` | Giá thấp thứ `k` | `ValueError` nếu `k` ngoài phạm vi |
| `reference_line` | `prices`: danh sách giá; `k`: số nguyên | Chuỗi `"Giá thấp thứ k: x nghìn"` | `"Không có sản phẩm"` khi danh sách rỗng; `"k phải từ 1 đến n"` khi `k` sai |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: tạo một bản sao của `prices`, tự sắp xếp bằng sắp xếp chèn, rồi lấy phần tử ở vị trí `k - 1`. Không thay đổi danh sách gốc.

Minh họa với `[30, 10, 20]`, `k = 2`:

1. Tạo bản sao: `[30, 10, 20]`.
2. Lượt `i = 1`, lấy `value = 10`; do `30 > 10`, đẩy `30` sang phải và chèn `10` vào đầu: `[10, 30, 20]`.
3. Lượt `i = 2`, lấy `value = 20`; do `30 > 20`, đẩy `30` sang phải và chèn `20` vào vị trí giữa: `[10, 20, 30]`.
4. Lấy chỉ số `k - 1 = 1`.
5. Trả về `20`.

Giải thuật:

1. Kiểm tra `1 <= k <= len(prices)`.
2. Tạo bản sao bằng `list(prices)`.
3. Duyệt từng phần tử chưa xếp; dùng `while` đẩy các phần tử lớn hơn sang phải và chèn phần tử hiện tại vào đúng vị trí.
4. Trả về phần tử ở chỉ số `k - 1`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: tự duy trì một max-heap có tối đa `k` phần tử. Gốc heap là giá lớn nhất trong các giá đang giữ; nếu gặp giá nhỏ hơn gốc thì thay gốc và sửa heap. Sau khi duyệt hết, gốc chính là giá thấp thứ `k`.

Minh họa với `[30, 10, 20]`, `k = 2`:

1. Bắt đầu heap rỗng.
2. Gặp `30`: heap chưa đủ 2 phần tử, thêm `30`; heap `[30]`.
3. Gặp `10`: thêm `10`; vì `30 >= 10`, heap vẫn `[30, 10]`.
4. Gặp `20`: vì `20 < heap[0] = 30`, thay gốc bằng `20`; sau khi sửa xuống, con `10` nhỏ hơn nên gốc giữ nguyên: heap `[20, 10]`.
5. Gốc heap là `20`, nên trả về `20`.

Giải thuật:

1. Kiểm tra `1 <= k <= len(prices)`.
2. Duyệt từng `value` trong `prices`.
3. Nếu heap chưa đủ `k`, thêm `value` và sửa lên; nếu heap đủ `k` nhưng `value` nhỏ hơn gốc heap, thay gốc và sửa xuống.
4. Trả về gốc heap.

## 4. Số đo thời gian

Thời gian là trung bình mỗi lần gọi sau 100 lần gọi, `k = 3`, dữ liệu ngẫu nhiên cố định. Các số liệu dưới đây là kết quả đo của các giải thuật tự viết hiện tại.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 27,0867 | 0,0801 |
| 2.000 | 105,1404 | 0,1659 |
| 4.000 | 427,7292 | 0,3296 |

Phiên bản Python, máy đo: Python 3.14.5 trên Windows 11 (10.0.26100).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n²)` do sắp xếp chèn | `O(n log k)` |
| Bộ nhớ phụ (Big-O) | `O(n)` do danh sách sắp xếp mới | `O(k)` do heap |
| Kết quả đo | Chậm hơn khi `n` tăng | Ít phép so sánh và nhanh hơn |
| Dễ đọc, dễ bảo trì | Rõ ràng, dễ theo dõi từng lượt chèn | Cần hiểu max-heap và hai thao tác sửa heap |
| Phù hợp bối cảnh | Tốt với danh sách nhỏ hoặc cần bản sao đã sắp xếp | Tốt khi chỉ cần vài giá thấp nhất |

## 6. Lựa chọn và lý do

Chọn giải pháp 2 cho `reference_line`. Với `k = 3`, giải pháp 2 chỉ giữ ba phần tử trong heap, giảm số phép so sánh và bộ nhớ phụ; kết quả đo cũng nhanh hơn khi `n` tăng. Giải pháp 1 vẫn hữu ích khi cần sắp xếp toàn bộ danh sách.

## 7. Chạy tay từng lượt

### 7.1 Giải pháp 1: sắp xếp chèn (k = 2)

Với `prices = [30, 10, 20]`:

| Lượt | Trạng thái trước | Thao tác | Trạng thái sau |
|---|---|---|---|
| `i = 1` | `[30, 10, 20]` | Lấy `value = 10`; `30 > 10`, đẩy `30` sang phải rồi chèn `10` | `[10, 30, 20]` |
| `i = 2` | `[10, 30, 20]` | Lấy `value = 20`; `30 > 20`, đẩy `30` sang phải rồi chèn `20` | `[10, 20, 30]` |

Vì `k - 1 = 1`, phần tử tại vị trí 1 là `20`.

### 7.2 Giải pháp 2: max-heap (k = 2)

Với `prices = [30, 10, 20]`:

| Lượt | Giá đang xét | Heap trước | Thao tác | Heap sau |
|---|---|---|---|---|
| 1 | `30` | `[]` | Heap chưa đủ 2, thêm `30` | `[30]` |
| 2 | `10` | `[30]` | Heap chưa đủ 2, thêm `10`; `30 >= 10` | `[30, 10]` |
| 3 | `20` | `[30, 10]` | `20 < 30`, thay gốc bằng `20`; sửa xuống, con `10` nhỏ hơn | `[20, 10]` |

Gốc heap là `20`, nên giá thấp thứ 2 là `20`.

### 7.3 Chạy tay với dữ liệu đề (k = 3)

Với `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`:

```text
Giá thấp thứ 3: 99 nghìn
```
