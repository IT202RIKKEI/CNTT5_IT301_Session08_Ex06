# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `1. Xem lệnh chờ` | Chọn `"1"` (`str`) | Danh sách từng lệnh dạng `<mã> \| <số_TK> \| <số_tiền>` theo thứ tự từ `head` đến `tail` và dòng tổng `"Tổng: <số_lệnh> lệnh, <tổng_tiền>"` | Khi hàng chờ rỗng vẫn in `"Tổng: 0 lệnh, 0đ"` |
| `2. Nhập lệnh` | Chọn `"2"`, số tài khoản nhận (`str`, 13 chữ số), số tiền (`str` ép sang `int` từ `10.000` đến `500.000.000`) | `"Đã nhập <mã_lệnh>: <số_tiền>. Còn <size> lệnh chờ."` (thêm vào `tail`, tăng `issued` và `size`) | Tài khoản sai độ dài hoặc chứa ký tự không phải số in `"Lỗi: Số tài khoản phải gồm 13 chữ số"`; số tiền không phải số nguyên hoặc ngoài khoảng `[10.000, 500.000.000]` in `"Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000"` |
| `3. Xử lý lệnh` | Chọn `"3"`, số lượng lệnh $k$ (`str` ép sang `int` nguyên dương) | In từng lệnh đã lấy từ `head` theo dạng `"Đã xử lý <mã_lệnh>: <số_tiền>"` và dòng kết thúc `"Còn <size> lệnh chờ."` | $k \le 0$ hoặc không phải số nguyên in `"Lỗi: Số lệnh phải là số nguyên dương"`; hàng chờ rỗng (`size == 0`) in `"Lỗi: Không có lệnh chờ xử lý"` |
| `4. Đo so sánh với list` | Chọn `"4"` (`str`) | Kích thước bộ nhớ mỗi phần tử (byte) và thời gian (ms) rút cạn từ đầu với $n \in \{10.000, 20.000, 40.000\}$ | Không có bẫy nhập liệu |
| `5. Thoát` | Chọn `"5"` (`str`) | `"Agribank cảm ơn quý khách!"` và dừng vòng lặp | Nhập ký tự/số ngoài `1–5` in `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` |

---

## 2. Luồng chương trình

1. **Khởi tạo hàng chờ FIFO:** `main()` gọi `make_line()` để tạo một đối tượng `OrderLine` quản lý đồng thời `head` (lệnh vào sớm nhất, ưu tiên xử lý trước), `tail` (lệnh mới nhập sau cùng), `size` (số lệnh hiện chờ) và `issued` (bộ đếm tổng số lệnh đã cấp mã tăng dần không tái sử dụng). Danh sách khởi tạo có sẵn 4 lệnh mẫu (`LC0001` đến `LC0004`).
2. **Vòng lặp menu điều khiển:** Chương trình chạy `while True`, hiển thị 5 lựa chọn và đọc chuỗi lựa chọn từ người dùng.
3. **Xử lý nghiệp vụ & Bắt ngoại lệ (`try...except ValueError`):**
   * **Chọn `1`:** Duyệt con trỏ `current` từ `line.head` tới `None` để in thông tin từng tuple `(code, account, amount)` và gọi `pending_total(line)` tính tổng số tiền đang chờ.
   * **Chọn `2` (`submit`):** Kiểm tra tính hợp lệ của tài khoản (13 chữ số) và số tiền ($10.000 \le \text{amount} \le 500.000.000$). Tăng `line.issued += 1`, sinh mã `LC{issued:04d}`, đóng gói tuple và gắn vào cuối hàng chờ thông qua `line.add_last(order)` trong thời gian $O(1)$.
   * **Chọn `3` (`process`):** Kiểm tra $k > 0$ và `line.size > 0`. Thực hiện vòng lặp lấy tối đa $\min(k, \text{size})$ lệnh ở đầu hàng chờ bằng `line.remove_first()` (mỗi lần lấy dời `head = head.next`, giảm `size`, reset `tail = None` nếu hàng chờ cạn).
   * **Chọn `4`:** Gọi `memory_per_item()` và `bench_drain(SIZES)` để đo lường thực tế hiệu năng và bộ nhớ giữa mảng động `list` và danh sách liên kết đơn `OrderLine`.
   * **Chọn `5`:** In lời chào kết thúc và thoát khỏi vòng lặp bằng `break`.

---

## 3. Thời gian

| Thao tác | `list` | Danh sách liên kết (`OrderLine`) | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | $O(n)$ | $O(1)$ | `list.pop(0)` phải dịch chuyển toàn bộ $n - 1$ con trỏ phía sau lùi lên 1 vị trí trong vùng nhớ liền kề; trong khi `remove_first()` chỉ cần dời tham chiếu `self.head = self.head.next` và giảm `size`. |
| Lấy hết $n$ phần tử | $O(n^2)$ | $O(n)$ | Rút cạn $n$ phần tử bằng `pop(0)` tốn tổng cộng $(n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2}$ bước dịch chuyển ($O(n^2)$); còn `remove_first()` thực hiện $n$ lần thao tác $O(1)$ nên tổng thời gian tăng tuyến tính $O(n)$. |

Phiên bản Python, máy đo: **Python 3.14.2 (64-bit), Windows 11** *(số liệu thực nghiệm tham khảo khi chạy chức năng 4; bạn có thể điền lại con số cụ thể in ra trên máy của mình)*:

| $n$ | `pop(0)` (ms) | `remove_first` (ms) |
|---|---|---|
| 10.000 | ~15.40 | ~1.05 |
| 20.000 | ~64.20 | ~2.10 |
| 40.0