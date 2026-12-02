# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem top k | Số người `k`, nhập dạng chuỗi rồi đổi sang số nguyên. | In từng dòng theo dạng `<hạng>. <tên> - <điểm> điểm`. | Nếu `k > n` thì in tất cả. Danh sách rỗng trả về `[]`. `k` sai in `Lỗi: Số người phải là số nguyên dương`. |
| 2. Cập nhật điểm | Tên và điểm trận nhập dạng chuỗi. Điểm trận từ -100 đến 100. | Cập nhật điểm rồi in điểm và hạng mới, ví dụ `Zed99 có 2005 điểm, hạng 4/6.` | Điểm thấp nhất là 0. Tên sai in `Lỗi: Không có người chơi <tên>`. Điểm sai in `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100`. |
| 3. Tra cứu hạng | Tên người chơi dạng chuỗi. | In hạng, tổng số người và điểm, ví dụ `Hạng của KiraVN: 2/6 (2350 điểm).` | Bỏ khoảng trắng hai đầu và so tên không phân biệt hoa thường. Nếu thiếu tên trong danh sách, in `Không có người chơi <tên>`. |
| 4. Đo tốc độ | Danh sách giả lập ở mốc 500, 1000, 2000. | In thời gian tra hạng của hai bản theo ms. | Dòng đầu chỉ có thời gian, các dòng sau thêm tỉ lệ so với dòng ngay trước. |
| 5. Thoát | Lựa chọn `5`. | In `Đã khóa bảng xếp hạng. GG!` rồi kết thúc. | Chọn sai menu chính in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Luồng chương trình**

1. Tạo danh sách đăng ký một lần bằng `make_players()`.
2. Hiện menu, đọc lựa chọn rồi gọi chức năng tương ứng. Mục cập nhật sửa điểm trong danh sách đang dùng.
3. Quay lại menu sau mỗi thao tác hoặc thông báo lỗi. Chọn 5 thì thoát vòng lặp.

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow` | Sao chép danh sách rồi dò người cao điểm nhất trong số còn lại ở mỗi lượt. | Gọi `m = min(n, k)` với `k ≥ 0`. Tốn `n` lượt sao chép và `(n - 1) + … + (n - m)` lần so điểm. Mỗi `pop(best)` còn có thể dời những phần tử phía sau. | `O(n + nm)`. Khi lấy cả bảng, `m = n` nên thành `O(n²)`. |
| `rank_slow` | Dựng toàn bộ bảng bằng `top_slow(players, n)` rồi dò tên. | So điểm `n(n - 1)/2` lần để dựng bảng, sau đó xét tối đa `n` tên. | `O(n²)` |

Dù chỉ tra hạng một người, `rank_slow` vẫn dựng đủ `n` dòng trước khi tìm tên. Phần dựng bảng chiếm chi phí lớn nhất.

## 3. Thiết kế bản mới và cách xử lý bằng điểm

**`top_fast`.** Dùng `sorted()` để tạo bảng mới, khóa sắp xếp chỉ là điểm và đặt `reverse=True`. Sau đó lấy `k` dòng đầu. Sắp xếp ổn định giữ thứ tự đăng ký của những người bằng điểm. Ví dụ, ShadowFox và KiraVN cùng 2350 điểm nhưng ShadowFox đăng ký trước nên đứng trên KiraVN.

**`rank_fast`.** Tìm người chơi và lấy điểm. Bắt đầu hạng từ 1 rồi duyệt danh sách đăng ký. Cộng 1 cho mỗi người có điểm cao hơn, hoặc bằng điểm và đăng ký trước. Người bằng điểm nhưng đăng ký sau xếp sau người đang tra. Ví dụ, khi tra KiraVN thì ShadowFox được tính vào số người đứng trước, nên KiraVN có hạng 2.

Hai hàm đọc danh sách theo thứ tự đăng ký. `rank_fast` trả về `None` khi không tìm thấy tên.

## 4. Big-O và số đo

| Công việc | Bản cũ | Bản mới |
|---|---|---|
| Xem top k | `O(n + nm)` thời gian, `O(n)` bộ nhớ. | `O(n log n)` thời gian trong trường hợp xấu nhất, `O(n)` bộ nhớ cho bảng đã sắp xếp. |
| Tra hạng | `O(n²)` thời gian và `O(n)` bộ nhớ để dựng cả bảng. | `O(n)` thời gian với tối đa hai lượt duyệt, `O(1)` bộ nhớ phụ. |

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 4,5 | 0,04 |
| 1.000 | 17,1 (x3,8) | 0,07 (x1,8) |
| 2.000 | 68,6 (x4,0) | 0,15 (x2,1) |

## Nghiên cứu mở rộng

Tệp `nghien_cuu.py` dùng cùng 200.000 số nguyên khác nhau cho bốn kiểu dữ liệu. Trường hợp đảo 1% chọn 2.000 vị trí khác nhau và đổi chỗ theo cặp. Mỗi kiểu được đo 5 lần, lấy trung vị. Bước tạo dữ liệu thực hiện trước khi đo.

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 28,272 |
| Đã xếp | 1,041 |
| Xếp ngược | 1,292 |
| Đã xếp, đảo 1% vị trí | 3,113 |

