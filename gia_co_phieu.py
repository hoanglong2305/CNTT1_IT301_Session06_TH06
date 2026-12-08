"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    error_message = "Giá phải là số nguyên từ 1.000 đến 10.000.000"
    if not isinstance(text, str):
        raise ValueError(error_message)

    # Loại bỏ khoảng trắng đầu/cuối và không chấp nhận dấu gạch dưới trong số nguyên
    cleaned_text = text.strip()
    if not cleaned_text or "_" in cleaned_text:
        raise ValueError(error_message)

    try:
        price = int(cleaned_text)
    except ValueError as exc:
        raise ValueError(error_message) from exc

    if price < 1000 or price > 10_000_000:
        raise ValueError(error_message)

    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")

    if not prices:
        return ([], None)

    # Lấy tối đa k phiên cuối theo đúng thứ tự phiên mà không sửa danh sách gốc
    recent_prices = prices[-k:]
    average_price = sum(recent_prices) // len(recent_prices)
    return (recent_prices, average_price)


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None

    # Duyệt một lượt bằng iterator để giữ bộ nhớ phụ O(1)
    price_iter = iter(prices)
    min_price = next(price_iter)
    min_day = 1
    best_profit = 0
    best_buy_day = 0
    best_sell_day = 0

    for current_day, current_price in enumerate(price_iter, start=2):
        profit = current_price - min_price
        # Chỉ cập nhật khi lãi lớn hơn hẳn -> ưu tiên phiên bán sớm nhất, rồi phiên mua sớm nhất
        if profit > best_profit:
            best_profit = profit
            best_buy_day = min_day
            best_sell_day = current_day
        # Chỉ cập nhật giá đáy khi nhỏ hơn hẳn -> giữ lại phiên mua sớm nhất nếu giá đáy lặp lại
        elif current_price < min_price:
            min_price = current_price
            min_day = current_day

    if best_profit <= 0:
        return None
    return (best_buy_day, best_sell_day, best_profit)


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    results = []
    for size in sizes:
        sample_prices = make_big_prices(size)
        # Đo thời gian chạy `number` lần rồi quy đổi sang mili-giây cho 1 lần gọi
        total_seconds = timeit.timeit(lambda: best_trade(sample_prices), number=number)
        avg_ms = (total_seconds / number) * 1000
        memory_bytes = sys.getsizeof(sample_prices)
        results.append((size, avg_ms, memory_bytes))
    return results
