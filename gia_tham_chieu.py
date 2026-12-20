"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""

import heapq


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    if not 1 <= k <= len(prices):
        raise ValueError("k phải từ 1 đến len(prices)")
    return sorted(prices)[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    if not 1 <= k <= len(prices):
        raise ValueError("k phải từ 1 đến len(prices)")
    return heapq.nsmallest(k, prices)[-1]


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
