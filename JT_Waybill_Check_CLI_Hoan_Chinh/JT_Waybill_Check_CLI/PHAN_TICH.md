# Phân tích và thiết kế: mã vận đơn J&T Express

## 1. Input / Output

| Chức năng | Input | Output bình thường | Trường hợp sai / đặc biệt |
|---|---|---|---|
| 1a. Kiểm tra một mã | Mã vận đơn nhập từ bàn phím | `Mã JT8402193752 hợp lệ.` hoặc `Mã JT8402193753 sai chữ số kiểm tra.` | Sai cấu trúc: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`. Chữ thường, khoảng trắng và dấu gạch ngang được làm sạch trước khi kiểm tra. |
| 1b. Tính chữ số kiểm tra | Chuỗi gồm đúng 9 chữ số | `Mã đầy đủ: JT2604559019` | Nhập thiếu/thừa hoặc có chữ: `Lỗi: Cần đúng 9 chữ số`. Menu phụ nhập khác 1, 2: `Lựa chọn không hợp lệ.` |
| 2. Nhận đơn | Mã vận đơn, tên người nhận | `Đã nhận JT2604559019 cho Phạm Minh Thư. Có 4 đơn.` | Sai dạng mã, sai Luhn, trùng mã, tên trống thì báo `Lỗi: ...` tương ứng và không thêm đơn. |
| 3. Kiểm tra lô mã | Các mã ngăn nhau bởi dấu phẩy | `Hợp lệ 2/4 mã.` và `Mã sai: JT12345, JT9999999990` | Giữ thứ tự mã sai, chỉ bỏ khoảng trắng hai đầu. Lô rỗng in `Hợp lệ 0/0 mã.`; nếu không có mã sai thì không in dòng `Mã sai`. |
| 4. Xem đơn đã nhận | Không cần nhập thêm | Mỗi dòng: `1. JT8402193752 \| Nguyễn Hoài An` | Nếu chưa có đơn: `Chưa có đơn nào.` |
| 5. Thoát | Chọn 5 | `Đã đóng ca nhận hàng. Tạm biệt!` | Menu chính nhập sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Hàm `receive` có các lỗi trả về qua `ValueError`: `Mã vận đơn phải gồm JT và 10 chữ số`, `Mã vận đơn sai chữ số kiểm tra`, `Mã <MÃ> đã được nhận`, `Người nhận không được để trống`. Chương trình menu thêm chữ `Lỗi: ` trước các thông báo này.

## 2. Luồng chương trình

1. Tạo danh sách đơn ban đầu bằng `make_parcels()`.
2. In menu chính và đọc lựa chọn.
3. Nếu chọn 1, in menu phụ; nhập một mã để chuẩn hóa, kiểm tra Luhn, hoặc nhập 9 chữ số để tính số kiểm tra.
4. Nếu chọn 2, nhập mã và người nhận; gọi `receive`. Chỉ thêm vào cuối danh sách khi dữ liệu đúng và mã chưa tồn tại.
5. Nếu chọn 3, tách các mã theo dấu phẩy, gọi `invalid_codes` rồi in số mã đúng và các mã sai.
6. Nếu chọn 4, in các đơn đã nhận theo thứ tự.
7. Nếu chọn 5, in lời chào và thoát. Các dữ liệu không hợp lệ được bắt lỗi, sau đó menu tiếp tục hiển thị.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | `text == ""` trả `""` | Xét `text[0]`: bỏ nếu là khoảng trắng/gạch ngang; ngược lại viết hoa và nối với `clean(text[1:])` | Mỗi lần gọi chuỗi ngắn đi 1 ký tự. |
| `luhn_sum(digits, double)` | `digits == ""` trả `0` | Đọc chữ số cuối; nhân đôi nếu `double` là `True` (quá 9 thì trừ 9); cộng với `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi giảm đi 1 chữ số. |
| `invalid_codes(codes)` | Danh sách rỗng `[]` trả `[]` | Xét mã đầu, chuẩn hóa và kiểm tra; nếu sai thêm mã đã `strip()` vào kết quả đệ quy của `codes[1:]` | Mỗi lần gọi giảm 1 mã. |

**Chạy tay `luhn_sum("8402193752", False)`**, xét từ phải sang trái:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có: 5 × 2 = 10, trừ 9 | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có: 3 × 2 | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có: 1 × 2 | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có: 0 × 2 | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có: 8 × 2 = 16, trừ 9 | 7 |
| 11 | Hết chuỗi | Trường hợp cơ sở | 0 |

Tổng cộng: `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40`. Vì `40 % 10 == 0`, mã `JT8402193752` hợp lệ.

**Tính chữ số kiểm tra**: với 9 chữ số `body`, gọi `luhn_sum(body, True)` vì sau khi thêm chữ số cuối, chữ số tận cùng của `body` sẽ ở vị trí thứ 2 tính từ phải qua. Chữ số cần thêm là `(10 - tong % 10) % 10`.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

Với chuỗi có `n` ký tự, lần cắt đầu chép `n - 1` ký tự, lần sau chép `n - 2` ký tự, cho đến 1 ký tự. Tổng số ký tự phải chép là:

`(n - 1) + (n - 2) + ... + 1 + 0 = n(n - 1)/2`.

Vì vậy chỉ riêng thao tác cắt chuỗi có độ phức tạp **O(n²)**. Hàm `clean` còn nối chuỗi trong quá trình trả kết quả, cũng có thể tạo thêm chi phí sao chép. Đệ quy sâu O(n) và dùng O(n) tầng lời gọi, nên chuỗi quá dài có thể gặp `RecursionError`. Với mã vận đơn ngắn thì vẫn phù hợp để luyện đệ quy.
