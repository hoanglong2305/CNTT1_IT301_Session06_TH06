# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá phiên mới | Chuỗi giá (str → int trong 1.000–10.000.000) | Đã thêm phiên <n>. | Bẫy 5 (ngoài khoảng, không phải số nguyên, rỗng): Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000 |
| 2. Xem k phiên gần nhất | Chuỗi số phiên k (str → int > 0) | Dãy giá cách nhau ,  và Trung bình <m> phiên: <giá> (làm tròn xuống) | Bẫy 3 (k > len(prices) lấy hết, m = len(prices); rỗng trả ([], None)). Bẫy 5 (k <= 0 hoặc sai kiểu): Lỗi: Số phiên phải là số nguyên dương |
| 3. Mua bán tốt nhất | Không nhập (dùng list prices) | Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu. | Bẫy 1 (giá giảm dần) & Bẫy 3 (< 2 phiên): Không có cách mua bán nào có lãi.. Bẫy 2 (cùng lãi): chọn bán sớm nhất, rồi mua sớm nhất. Bẫy 4: 500.000 phiên < 1s |
| 4. Đo hiệu năng | Không nhập (n = 50.000, 100.000, 200.000) | Bảng n \| best_trade (ms) \| getsizeof list giá (byte) kèm hệ số (x...) | Bẫy 4: chạy xong trong vài chục ms |
| 5. Thoát | "5" | Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt! | Không có |
| Menu sai | Chuỗi khác 1–5 | — | Bẫy 5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. (tiếp tục lặp) |

## 2. Luồng chương trình

1. Khởi tạo prices = make_prices().
2. Lặp vô hạn: in menu → đọc lựa chọn choice:
   - 1: nhập giá → gọi add_price(prices, text) → in kết quả hoặc Lỗi: ....
   - 2: nhập k → kiểm tra nguyên dương → gọi recent_average(prices, k) → in danh sách giá và trung bình hoặc Lỗi: ....
   - 3: gọi best_trade(prices) (duyệt 1 lượt: giữ min_price/min_day sớm nhất khi price < min_price, cập nhật lãi khi profit > best_profit) → in kết quả hoặc không có lãi.
   - 4: gọi benchmark(SIZES) → in bảng thời gian và getsizeof.
   - 5: in lời chào tạm biệt và dừng vòng lặp.
   - Khác: báo lựa chọn không hợp lệ và lặp lại.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n(n - 1) / 2 cặp (~n(n - 1) phép so sánh) | Thời gian O(n²), bộ nhớ phụ O(1) | ~1,25 × 10¹¹ cặp → khoảng **> 2,5 giờ** trên Python |
| Một lượt | n - 1 đến 2(n - 1) phép so sánh | Thời gian O(n), bộ nhớ phụ O(1) | 15,41 ms × 2,5 ≈ **38,5 ms** (< 0,04s) |

Chạy tay trên 10 phiên mẫu:

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500đ | Phiên 1 (97.500đ) | Chưa có |
| 2 | 98.200đ | Phiên 1 (97.500đ) | 700đ (1 → 2) |
| 3 | 96.800đ | Phiên 3 (96.800đ) | 700đ (1 → 2) |
| 4 | 95.400đ | Phiên 4 (95.400đ) | 700đ (1 → 2) |
| 5 | 99.100đ | Phiên 4 (95.400đ) | 3.700đ (4 → 5) |
| 6 | 101.300đ | Phiên 4 (95.400đ) | 5.900đ (4 → 6) |
| 7 | 100.200đ | Phiên 4 (95.400đ) | 5.900đ (4 → 6) |
| 8 | 102.800đ | Phiên 4 (95.400đ) | 7.400đ (4 → 8) |
| 9 | 101.900đ | Phiên 4 (95.400đ) | 7.400đ (4 → 8) |
| 10 | 103.500đ | Phiên 4 (95.400đ) | 8.100đ (4 → 10) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14.5 (64-bit), Windows 11, CPU AMD64.

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 3.46 | 444.376 |
| 100.000 | 7.58 (x2.2) | 800.984 (x1.8) |
| 200.000 | 15.41 (x2.0) | 1.624.056 (x2.0) |

- **Khi n gấp đôi:** thời gian chạy tăng khoảng **2,0–2,2 lần** (đúng O(n)); getsizeof tăng khoảng **1,8–2,0 lần** (lệch nhẹ quanh 2x do Python cấp phát dư dung lượng cho list).
- **getsizeof có tính bộ nhớ các số bên trong không?** **Không.** sys.getsizeof(prices) chỉ tính phần header và mảng con trỏ (8 byte/phần tử trên 64-bit) của riêng list, không tính bộ nhớ của từng đối tượng int bên trong (~28 byte mỗi số).
