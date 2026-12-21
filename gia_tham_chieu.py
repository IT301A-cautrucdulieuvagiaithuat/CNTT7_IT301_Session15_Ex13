"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    if not 1 <= k <= len(prices):
        raise ValueError("k phải từ 1 đến len(prices)")

    copied = list(prices)
    for i in range(1, len(copied)):
        value = copied[i]
        j = i - 1
        while j >= 0 and copied[j] > value:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = value

    return copied[k - 1]


def _sift_up_max(heap, index):
    """Đưa phần tử ở index lên để heap vẫn là max-heap."""
    while index > 0:
        parent = (index - 1) // 2
        if heap[parent] >= heap[index]:
            break
        heap[parent], heap[index] = heap[index], heap[parent]
        index = parent


def _sift_down_max(heap, index):
    """Đưa phần tử ở index xuống để heap vẫn là max-heap."""
    size = len(heap)
    while True:
        left = 2 * index + 1
        right = left + 1
        largest = index

        if left < size and heap[left] > heap[largest]:
            largest = left
        if right < size and heap[right] > heap[largest]:
            largest = right
        if largest == index:
            break

        heap[index], heap[largest] = heap[largest], heap[index]
        index = largest


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    if not 1 <= k <= len(prices):
        raise ValueError("k phải từ 1 đến len(prices)")

    heap = []
    for value in prices:
        if len(heap) < k:
            heap.append(value)
            _sift_up_max(heap, len(heap) - 1)
        elif value < heap[0]:
            heap[0] = value
            _sift_down_max(heap, 0)

    return heap[0]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước."""
    if not prices:
        return "Không có sản phẩm"

    if not 1 <= k <= len(prices):
        return "k phải từ 1 đến %d" % len(prices)

    return "Giá thấp thứ %d: %d nghìn" % (k, kth_cheapest_v2(prices, k))


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
