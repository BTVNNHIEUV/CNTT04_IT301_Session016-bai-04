# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Quét vé | Mã vé (`str`) | `Mời vào, ghế <ghế>.` | Vé đã quét: `Lỗi: Vé <MÃ> đã quét, ghế <ghế>`; vé không thuộc suất (vé lạ hoặc vé đã hoàn): `Lỗi: Vé không thuộc suất chiếu này: <MÃ>` |
| 2. Hoàn vé | Mã vé (`str`) | `Đã hoàn vé, ghế <ghế> được mở bán lại.` | Vé đã quét: `Lỗi: Vé đã quét, không hoàn được`; vé không thuộc suất (kể cả vé vừa hoàn): `Lỗi: Vé không thuộc suất chiếu này: <MÃ>` |
| 3. Thống kê suất chiếu (menu phụ) | Lựa chọn (`str`: `1` hoặc `2`) | `1` → `Đã vào k/n khách`; `2` → `Chưa vào: LT1002 (F08), ...`; nếu tất cả đã vào → `Chưa vào: không có` | Lựa chọn khác `1`, `2`: `Lựa chọn không hợp lệ.` |
| 4. Thoát | Phím `4` (`str`) | `Đã vào k/n khách. Đóng cửa phòng chiếu!` | Menu chính nhập khác `1`..`4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Các bẫy dữ liệu cụ thể:

- **Bẫy 1 — Quét hai lần:** lần hai báo `Vé <MÃ> đã quét, ghế <ghế>`, không thêm vào `scanned` nên số khách đã vào không đổi.
- **Bẫy 2 — Vé lạ, vé đã hoàn:** mã không có trong `tickets` (suất khác hoặc vừa bị `refund` xóa) đều báo `Vé không thuộc suất chiếu này: <MÃ>`.
- **Bẫy 3 — Hoàn vé đã quét:** bị từ chối `Vé đã quét, không hoàn được`; vé vẫn nằm trong `tickets` và `scanned`, vẫn tính là đã vào.
- **Bẫy 4 — Thống kê:** sau khi hoàn vé, tổng số vé `n` giảm; danh sách chưa vào giữ đúng thứ tự bán; khi `not_arrived` rỗng thì in `Chưa vào: không có`.
- **Bẫy 5 — Sự kiện lớn:** suất 100.000 vé, quét 50.000 vé trong 2 giây; `scan` không duyệt danh sách vé.

## 2. Luồng chương trình

- `make_show()` trả dict `tickets` mã vé → ghế theo đúng thứ tự bán (8 vé mẫu `LT1001`..`LT1008`).
- `scan(tickets, scanned, code_text)`:
  1. Chuẩn hóa mã vé: bỏ khoảng trắng hai đầu, đổi thành chữ hoa.
  2. Nếu mã không có trong `tickets` → báo `ValueError("Vé không thuộc suất chiếu này: <MÃ>")`.
  3. Nếu mã đã có trong set `scanned` → báo `ValueError("Vé <MÃ> đã quét, ghế <ghế>")`.
  4. Thêm mã vào `scanned` và trả ghế `tickets[mã]`.
- `refund(tickets, scanned, code_text)`:
  1. Chuẩn hóa mã vé.
  2. Nếu mã không có trong `tickets` → báo `ValueError("Vé không thuộc suất chiếu này: <MÃ>")`.
  3. Nếu mã đã có trong `scanned` → báo `ValueError("Vé đã quét, không hoàn được")`.
  4. Xóa vé khỏi `tickets` bằng `pop` (để ghế mở bán lại và vé không còn thuộc suất chiếu) và trả ghế.
- `arrived_line(tickets, scanned)`: trả chuỗi `Đã vào k/n khách` với `k = len(scanned)`, `n = len(tickets)`.
- `not_arrived(tickets, scanned)`: duyệt `tickets.items()` theo thứ tự bán, giữ các mã chưa có trong `scanned`, định dạng `mã (ghế)`.
- `main()`: lặp hiện menu chính, đọc lựa chọn; `scan`/`refund` bắt `ValueError` in `Lỗi: <thông báo>`; chọn `3` mở menu phụ thống kê (`1` in `arrived_line`, `2` in `Chưa vào: ...` hoặc `Chưa vào: không có`); chọn `4` in `arrived_line` kèm `. Đóng cửa phòng chiếu!` rồi thoát.

## 3. Sau từng thao tác

| Thao tác | `scanned` | Số vé của suất (`tickets`) | Kết quả |
|---|---|---|---|
| Ban đầu (`make_show`) | `{}` | 8 vé (`LT1001`..`LT1008`) | Sẵn sàng soát vé |
| Quét `LT1001` | `{LT1001}` | 8 | `Mời vào, ghế F07.` |
| Quét lại `lt1001` | `{LT1001}` (không đổi) | 8 | `Lỗi: Vé LT1001 đã quét, ghế F07` |
| Quét `LT2001` | `{LT1001}` (không đổi) | 8 | `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| Quét `lt1003` | `{LT1001, LT1003}` | 8 | `Mời vào, ghế G01.` |
| Hoàn `LT1005` (chưa quét) | `{LT1001, LT1003}` (không đổi) | 7 (bỏ `LT1005`) | `Đã hoàn vé, ghế H10 được mở bán lại.` |
| Hoàn `LT1003` (đã quét) | `{LT1001, LT1003}` (không đổi) | 7 | `Lỗi: Vé đã quét, không hoàn được` |
| Thống kê `1` | `{LT1001, LT1003}` | 7 | `Đã vào 2/7 khách` |
| Thống kê `2` | `{LT1001, LT1003}` | 7 | `Chưa vào: LT1002 (F08), LT1004 (G02), LT1006 (H11), LT1007 (A01), LT1008 (A02)` |
| Thống kê lựa chọn `9` | `{LT1001, LT1003}` | 7 | `Lựa chọn không hợp lệ.` |
| Quét `LT1005` (đã hoàn nên không còn vé) | `{LT1001, LT1003}` (không đổi) | 7 | `Lỗi: Vé không thuộc suất chiếu này: LT1005` |
| Menu chính nhập `8` | `{LT1001, LT1003}` | 7 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| Thoát (`4`) | `{LT1001, LT1003}` | 7 | `Đã vào 2/7 khách. Đóng cửa phòng chiếu!` |

## 4. Vì sao dùng dict và set; Big-O

- **Vì sao vé của suất chiếu là `dict`:** cần tra cứu nhanh theo mã vé để lấy ghế, kiểm tra vé thuộc suất, xóa vé khi hoàn; dict cho các thao tác này trung bình `O(1)`. Ngoài ra dict giữ thứ tự chèn nên `tickets.items()` vẫn đúng thứ tự bán, phục vụ `not_arrived`.
- **Vì sao vé đã quét là `set`:** chỉ cần biết một mã vé đã được quét hay chưa, không cần ghế hay thứ tự; set kiểm tra `in` và thêm phần tử trung bình `O(1)`. Nếu lưu list và dùng `in` thì mỗi lần quét phải duyệt `O(k)` vé đã quét, sẽ nghẽn ở sự kiện lớn; set giúp `scan` không duyệt danh sách vé.
- **Big-O:**
  - `scan`: trung bình `O(1)` (kiểm tra `tickets`, kiểm tra `scanned`, thêm vào set).
  - `refund`: trung bình `O(1)` (kiểm tra `tickets`, kiểm tra `scanned`, `tickets.pop`).
  - `arrived_line`: `O(1)` nhờ `len` của set và dict.
  - `not_arrived`: `O(n)` với `n = len(tickets)` vì phải liệt kê toàn bộ vé còn lại theo thứ tự bán để lọc vé chưa quét; với 100.000 vé vẫn xử lý nhanh.
  - Bộ nhớ: `O(n)` cho `n` vé trong suất chiếu.
