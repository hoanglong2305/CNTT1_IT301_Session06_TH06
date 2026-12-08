"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def parse_positive_int(text):
    """Chuyển chuỗi nhập thành số nguyên dương; sai định dạng hoặc <= 0 sẽ báo ValueError."""
    error_message = "Số phiên phải là số nguyên dương"
    cleaned_text = text.strip()
    if not cleaned_text or "_" in cleaned_text:
        raise ValueError(error_message)
    try:
        value = int(cleaned_text)
    except ValueError as exc:
        raise ValueError(error_message) from exc
    if value <= 0:
        raise ValueError(error_message)
    return value


def handle_add_price(prices):
    """Xử lý chức năng 1: thêm giá đóng cửa phiên mới."""
    raw_price = input("Giá đóng cửa (đồng): ")
    try:
        session_count = add_price(prices, raw_price)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm phiên {session_count}.")


def handle_recent_average(prices):
    """Xử lý chức năng 2: xem k phiên gần nhất và giá trung bình làm tròn xuống."""
    raw_count = input("Số phiên: ")
    try:
        session_k = parse_positive_int(raw_count)
        recent_prices, avg_price = recent_average(prices, session_k)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if not recent_prices:
        print("Chưa có dữ liệu phiên nào.")
        return

    formatted_prices = ", ".join(money(price) for price in recent_prices)
    print(formatted_prices)
    print(f"Trung bình {len(recent_prices)} phiên: {money(avg_price)}")


def handle_best_trade(prices):
    """Xử lý chức năng 3: tìm thời điểm mua bán tốt nhất trong quá khứ."""
    trade_result = best_trade(prices)
    if trade_result is None:
        print("Không có cách mua bán nào có lãi.")
        return
    buy_day, sell_day, profit = trade_result
    print(f"Mua phiên {buy_day}, bán phiên {sell_day}: lãi {money(profit)} mỗi cổ phiếu.")


def handle_benchmark():
    """Xử lý chức năng 4: đo thời gian chạy best_trade và bộ nhớ list giá."""
    rows = benchmark(SIZES)
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    prev_ms = None
    for size, elapsed_ms, memory_bytes in rows:
        if prev_ms is None or prev_ms <= 0:
            time_col = f"{elapsed_ms:.2f}"
        else:
            ratio = elapsed_ms / prev_ms
            time_col = f"{elapsed_ms:.2f} (x{ratio:.1f})"
        print(f"{size} | {time_col} | {memory_bytes}")
        prev_ms = elapsed_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if choice == "1":
            handle_add_price(prices)
        elif choice == "2":
            handle_recent_average(prices)
        elif choice == "3":
            handle_best_trade(prices)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
