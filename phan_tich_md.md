# Phân tích lỗi bộ đếm Merge sort (`dem_so_sanh.py`)

## 1. Chạy tay `merge_dem([10, 14, 29], [13, 37])` trên mã hiện tại

| Vòng `while` | Cặp so sánh | Kết quả `<=` | Nhánh chạy | `dem` sau vòng |
| :---: | :---: | :---: | :---: | :---: |
| 1 | `10` vs `13` | Đúng | `if` (`dem += 1`) | `1` |
| 2 | `14` vs `13` | Sai | `else` (không tăng) | `1` |
| 3 | `14` vs `37` | Đúng | `if` (`dem += 1`) | `2` |
| 4 | `29` vs `37` | Đúng | `if` (`dem += 1`) | `3` |

- **Nối đuôi:** `i == 3` (`len(left)`), `result.extend(right[1:])` -> nối `[37]`.
- **Mã cũ trả về:** `dem = 3`.
- **Thực tế có:** **4** phép so sánh (mỗi lần lặp `while` đều so sánh `left[i]` với `right[j]`).

## 2. Dòng làm thiếu trong `merge_dem` và cách sửa

- **Dòng gây lỗi:** Đặt `dem += 1` bên trong nhánh `if left[i] <= right[j]:`.
- **Phép so sánh bị bỏ sót:** Mọi lần `left[i] > right[j]` (nhánh `else`) đều thực hiện so sánh hai phần tử nhưng không được đếm.
- **Cách sửa (1 dòng):** Đưa `dem += 1` lên ngay đầu thân vòng `while` (trước `if left[i] <= right[j]:`).

## 3. Cây chia của 5 chuyến `[290, 250, 310, 250, 275]`

- **Trộn `[290]` + `[250]`** -> `[250, 290]`: **1** phép so sánh *(mã cũ cộng vào tổng)*
- **Trộn `[250]` + `[275]`** -> `[250, 275]`: **1** phép so sánh *(mã cũ **KHÔNG** cộng vào `dem_right`)*
- **Trộn `[310]` + `[250, 275]`** -> `[250, 275, 310]`: **2** phép so sánh *(mã cũ **KHÔNG** cộng vào `dem_right`)*
- **Trộn `[250, 290]` + `[250, 275, 310]`** -> `[250, 250, 275, 290, 310]`: **4** phép so sánh *(mã cũ cộng vào tổng)*

## 4. Dòng làm `merge_sort_dem` bỏ sót và hệ quả tỉ lệ ~2,01

- **Dòng gây lỗi:** `return merged, dem_left + dem_merge` (thiếu `+ dem_right`).
- **Các lần trộn còn được cộng:** Chỉ còn chuỗi trộn dọc theo biên trái (và lần trộn gốc), toàn bộ cây con bên phải bị loại bỏ.
- **Vì sao tổng cỡ `O(n)` (tỉ lệ ~2,01):** Khi bỏ `dem_right`, số đếm dồn về bậc `O(n)` thay vì `O(n log n)`. Với `n` gấp đôi, `dem(2n) / dem(n)` xấp xỉ `2.0` (thực tế `1987 / 988 = 2.01`, `3987 / 1987 = 2.01`).

## 5. Số đếm sau khi sửa trên 5 chuyến

- Tổng đúng: `1 + 1 + 2 + 4 = 8`, khớp chính xác với tổng số phép so sánh của 4 nút trộn trên cây chia.

## 6. Trần `số tầng × n` với `n = 4.000`

- Số lần chia đôi từ `4.000` tới `1`: `4000 -> 2000 -> 1000 -> 500 -> 250 -> 125 -> 62 -> 31 -> 15 -> 7 -> 3 -> 1` (**12** tầng).
- Trần: `12 * 4000 = 48.000`.
- Số đếm thật: `42.768`.
- Nằm dưới trần: `48.000 - 42.768 = 5.232`.

## 7. Phần nối đuôi (`extend`)

- Khi một bên đã hết, phần còn lại chỉ được chép thẳng vào `result` mà không có phép so sánh phần tử nào nên không tính vào bộ đếm.
- Nếu tính cả phần tử được `extend` trên 5 chuyến:
  - `[310]` + `[250, 275]` nối thêm `310` (1)
  - `[250, 290]` + `[250, 275, 310]` nối thêm `310` (1)
  - Tổng: `8 + 2 = 10`.

## 8. Bốn bộ thử cho `merge_dem`

| Trường hợp | Input `(left, right)` | Mong đợi `(merged, dem)` | Kết quả thật |
| :--- | :--- | :--- | :--- |
| Một bên rỗng | `([], [1, 2])` | `([1, 2], 0)` | `([1, 2], 0)` |
| Bên trái hết trước | `([1, 2], [3, 4, 5])` | `([1, 2, 3, 4, 5], 2)` | `([1, 2, 3, 4, 5], 2)` |
| Bên phải hết trước | `([3, 4, 5], [1, 2])` | `([1, 2, 3, 4, 5], 2)` | `([1, 2, 3, 4, 5], 2)` |
| Có phần tử bằng nhau | `([1, 2, 2], [2, 2, 3])` | `([1, 2, 2, 2, 2, 3], 5)` | `([1, 2, 2, 2, 2, 3], 5)` |