# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices`: danh sách giá; `k`: số nguyên từ 1 đến `len(prices)` | Giá thấp thứ `k` | `ValueError` nếu `k` ngoài phạm vi |
| `kth_cheapest_v2` | `prices`: danh sách giá; `k`: số nguyên từ 1 đến `len(prices)` | Giá thấp thứ `k` | `ValueError` nếu `k` ngoài phạm vi |
| `reference_line` | `prices`: danh sách giá; `k`: số nguyên | Chuỗi `"Giá thấp thứ k: x nghìn"` | `"Không có sản phẩm"` khi danh sách rỗng; `"k phải từ 1 đến n"` khi `k` sai |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: tạo một bản sao đã sắp xếp của `prices`, rồi lấy phần tử ở vị trí `k - 1`. Không thay đổi danh sách gốc.

Minh họa với `[30, 10, 20]`, `k = 2`:

1. Sao chép và sắp xếp: `[10, 20, 30]`.
2. Lấy chỉ số `k - 1 = 1`.
3. Trả về `20`.

Giải thuật:

1. Kiểm tra `1 <= k <= len(prices)`.
2. Gọi `sorted(prices)` để tạo danh sách mới đã sắp xếp.
3. Trả về phần tử ở chỉ số `k - 1`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: dùng `heapq.nsmallest(k, prices)` để lấy `k` phần tử nhỏ nhất, rồi lấy phần tử cuối của danh sách kết quả. Với `k` nhỏ, cách này chỉ giữ tối đa `k` phần tử trong heap.

Minh họa với `[30, 10, 20]`, `k = 2`:

1. Chọn hai giá nhỏ nhất: `[10, 20]`.
2. Phần tử cuối là giá thấp thứ 2.
3. Trả về `20`.

Giải thuật:

1. Kiểm tra `1 <= k <= len(prices)`.
2. Gọi `heapq.nsmallest(k, prices)`.
3. Trả về phần tử cuối của kết quả.

## 4. Số phép so sánh và số đo

Số phép so sánh được đếm bằng đối tượng có `__lt__` tăng biến đếm. Thời gian là trung bình mỗi lần gọi sau 100 lần gọi, `k = 3`, dữ liệu ngẫu nhiên cố định.

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 8.655 | 1.037 | 0,0205 | 0,0177 |
| 2.000 | 19.307 | 2.039 | 0,0463 | 0,0346 |
| 4.000 | 42.634 | 4.030 | 0,1739 | 0,0679 |

Phiên bản Python, máy đo: Python 3.14.5 trên Windows 11 (10.0.26100).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n log n)` | `O(n log k)` |
| Bộ nhớ phụ (Big-O) | `O(n)` do danh sách sắp xếp mới | `O(k)` do heap |
| Kết quả đo | Chậm hơn khi `n` tăng | Ít phép so sánh và nhanh hơn |
| Dễ đọc, dễ bảo trì | Rất rõ ràng, ít code | Cần hiểu `heapq.nsmallest` |
| Phù hợp bối cảnh | Tốt khi cần toàn bộ danh sách đã sắp xếp | Tốt khi chỉ cần vài giá thấp nhất |

## 6. Lựa chọn và lý do

Chọn giải pháp 2 cho `reference_line`. Với `k = 3`, giải pháp 2 chỉ giữ ba phần tử trong heap, giảm số phép so sánh và bộ nhớ phụ; kết quả đo cũng nhanh hơn khi `n` tăng. Giải pháp 1 vẫn hữu ích khi cần sắp xếp toàn bộ danh sách.

## 7. Chạy tay (k = 3)

Với `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`:

```text
Giá thấp thứ 3: 99 nghìn
```
