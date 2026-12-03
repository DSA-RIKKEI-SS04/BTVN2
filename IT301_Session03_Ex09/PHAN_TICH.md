# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP TRA CỨU GIAO DỊCH

## 1. Phân tích Input / Output

### 1.1. Hàm `find_transaction(codes, target, index=0)`
* **Input:**
  * `codes`: `list[str]` — danh sách các mã giao dịch.
  * `target`: `str` — mã giao dịch cần tìm.
  * `index`: `int` — vị trí bắt đầu xét (mặc định `0`).
* **Output (`int`):**
  * **Trường hợp thường:** Trả về chỉ số đầu tiên (tính từ `0`) của phần tử khớp với `target` sau chuẩn hóa; trả về `-1` nếu không tìm thấy.
  * **Bẫy 1 (viết thường, thừa khoảng trắng):** Chuẩn hóa cả `codes[index]` và `target` bằng `normalize()` nên vẫn trả về đúng chỉ số (ví dụ `"mm2405 "` trả về `4`).
  * **Bẫy 2 (mã bị trùng):** Dừng ngay ở lần khớp đầu tiên từ trái sang phải nên trả về chỉ số xuất hiện đầu tiên (`1` với `"MM2402"`).
  * **Bẫy 3 (danh sách rỗng `[]`):** `index = 0 >= len(codes)` thỏa điều kiện dừng ngay lập tức, trả về `-1`.
  * **Bẫy 4 (mã cần tìm trống):** Nếu gọi trực tiếp với `target = "   "` và trong `codes` không có chuỗi toàn khoảng trắng, hàm duyệt hết danh sách và trả về `-1`.
  * **Bẫy 5 (danh sách dài 600 phần tử):** Trả về `599` (nếu nằm ở dòng cuối) mà không vượt quá giới hạn đệ quy mặc định của Python (~1000).

### 1.2. Hàm `count_matches(codes, target, index=0)`
* **Input:**
  * `codes`: `list[str]` — danh sách các mã giao dịch.
  * `target`: `str` — mã giao dịch cần đếm.
  * `index`: `int` — vị trí bắt đầu đếm (mặc định `0`).
* **Output (`int`):**
  * **Trường hợp thường:** Trả về tổng số phần tử từ `index` đến cuối danh sách khớp với `target` sau chuẩn hóa.
  * **Bẫy 1 (viết thường, thừa khoảng trắng):** Đếm chính xác các bản ghi dù định dạng chữ hoa/thường hay khoảng trắng khác nhau.
  * **Bẫy 2 (mã bị trùng):** Trả về tổng số lần xuất hiện (ví dụ `2` với `"MM2402"`).
  * **Bẫy 3 (danh sách rỗng `[]`):** Trả về `0`.
  * **Bẫy 4 (mã cần tìm trống):** Trả về `0` (nếu không có phần tử rỗng trong danh sách).
  * **Bẫy 5 (danh sách dài 600 phần tử):** Trả về đúng số lần khớp (ví dụ `1`).

### 1.3. Hàm `search_message(codes, target)`
* **Input:**
  * `codes`: `list[str]` — danh sách mã giao dịch.
  * `target`: `str` — mã giao dịch nhân viên nhập.
* **Output (`str`):**
  * **Trường hợp thường:** `"Tìm thấy <MÃ_CHUẨN_HÓA> ở dòng <index + 1>."` hoặc `"Không tìm thấy giao dịch <MÃ_CHUẨN_HÓA>."`.
  * **Bẫy 1:** Hiển thị mã đã chuẩn hóa in hoa, gọn khoảng trắng (ví dụ `"Tìm thấy MM2405 ở dòng 5."`).
  * **Bẫy 2:** `"Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng)."`
  * **Bẫy 3:** `"Không tìm thấy giao dịch MM2401."`
  * **Bẫy 4:** Kiểm tra `normalize(target) == ""` trước khi gọi đệ quy, trả về ngay `"Mã giao dịch trống, vui lòng nhập lại."`.
  * **Bẫy 5:** `"Tìm thấy MM0600 ở dòng 600."`

---

## 2. Kiểm tra 3 câu hỏi đệ quy (Lesson 01)

### 2.1. Hàm `find_transaction(codes, target, index=0)`
1. **Trường hợp cơ sở là gì?**
   * `index >= len(codes)`: đã duyệt qua phần tử cuối cùng mà không thấy, trả về `-1`.
   * `normalize(codes[index]) == normalize(target)`: tìm thấy mã khớp tại `index`, dừng đệ quy và trả về `index`.
2. **Phần ghép từ kết quả nhỏ hơn ra sao?**
   * Nếu phần tử tại `index` chưa khớp, kết quả của bài toán từ `index` chính là kết quả tìm kiếm trên đoạn từ `index + 1` trở đi (`return find_transaction(codes, target, index + 1)`).
3. **Mỗi lần gọi tiến về cơ sở thế nào?**
   * Tham số `index` tăng thêm `1` sau mỗi lời gọi đệ quy (`index -> index + 1`), nên `index` tiến dần tới `len(codes)` và chắc chắn chạm trường hợp cơ sở.

### 2.2. Hàm `count_matches(codes, target, index=0)`
1. **Trường hợp cơ sở là gì?**
   * `index >= len(codes)`: không còn phần tử nào để xét, trả về `0`.
2. **Phần ghép từ kết quả nhỏ hơn ra sao?**
   * Xác định `matched = 1` nếu `codes[index]` khớp `target` (ngược lại `0`), sau đó cộng với số lượng phần tử khớp ở phần còn lại: `matched + count_matches(codes, target, index + 1)`.
3. **Mỗi lần gọi tiến về cơ sở thế nào?**
   * Tham số `index` tăng `1` ở mỗi bước gọi đệ quy, tiến thẳng về `len(codes)`.

---

## 3. Thiết kế giải pháp: So sánh cắt `codes[1:]` và truyền `index`

| Tiêu chí | Đệ quy cắt list (`codes[1:]`) | Đệ quy truyền vị trí (`index`) |
| :--- | :--- | :--- |
| **Cách hoạt động** | Tạo một danh sách con mới bỏ phần tử đầu tiên ở mỗi lần gọi. | Giữ nguyên danh sách gốc trong bộ nhớ đệm, chỉ tăng chỉ số `index`. |
| **Số phần tử sao chép** | $(n - 1) + (n - 2) + \dots + 1 = rac{n(n - 1)}{2}$ phần tử. | **0 phần tử** bị sao chép. |
| **Ví dụ với $n = 600$** | Sao chép tới $rac{600 	imes 599}{2} = 179.700$ phần tử. | Sao chép **0 phần tử**. |
| **Độ phức tạp bộ nhớ** | $O(n^2)$ | $O(n)$ (chỉ tốn bộ nhớ cho call stack). |

**Kết luận:** Truyền chỉ số `index` đáp ứng trọn vẹn cả hai ràng buộc hạ tầng: không làm biến đổi danh sách gốc và không tốn chi phí sao chép bộ nhớ.

---

## 4. Chạy tay `find_transaction(["A", "B", "C"], "C")`

1. **Gọi xuống (Top-down):**
   * **Lời gọi 1:** `find_transaction(["A", "B", "C"], "C", index=0)` -> `normalize("A") != "C"` -> gọi tiếp `index=1`.
   * **Lời gọi 2:** `find_transaction(["A", "B", "C"], "C", index=1)` -> `normalize("B") != "C"` -> gọi tiếp `index=2`.
   * **Lời gọi 3:** `find_transaction(["A", "B", "C"], "C", index=2)` -> `normalize("C") == "C"` -> **chạm trường hợp cơ sở**, trả về `2`.
2. **Quay lên (Bottom-up):**
   * **Lời gọi 3** trả về `2` cho **Lời gọi 2**.
   * **Lời gọi 2** nhận `2` và trả về `2` cho **Lời gọi 1**.
   * **Lời gọi 1** nhận `2` và trả kết quả cuối cùng là **`2`**.

---

## 5. Call stack ở dòng 600 và tình huống 5.000 giao dịch (Lesson 03)

### 5.1. Call stack lúc sâu nhất khi tìm mã ở dòng 600 (`index = 599`)
Có tổng cộng **600 khung ngăn xếp (stack frames)** xếp chồng lên nhau từ đáy lên đỉnh:

```text
[ĐỈNH STACK - Frame 600] find_transaction(codes, target, index=599)  <-- Khớp ở đây, trả về 599
[Frame 599]              find_transaction(codes, target, index=598)
...
[Frame 3]                find_transaction(codes, target, index=2)
[Frame 2]                find_transaction(codes, target, index=1)
[ĐÁY STACK - Frame 1]    find_transaction(codes, target, index=0)
```

### 5.2. Nếu khách có 5.000 giao dịch thì chuyện gì xảy ra?
* Python đặt giới hạn độ sâu đệ quy mặc định (`sys.getrecursionlimit()`) là **1.000**.
* Khi duyệt tới khoảng phần tử thứ 1.000, ngăn xếp bị tràn và chương trình văng ngoại lệ **`RecursionError: maximum recursion depth exceeded`**.
* **Đề xuất cách xử lý:**
  1. **Tối ưu nhất cho môi trường thực tế (Production):** Chuyển sang dùng vòng lặp (`for` / `enumerate`) để đạt độ phức tạp bộ nhớ phụ $O(1)$ và không bao giờ bị giới hạn bởi call stack.
  2. **Nếu bắt buộc giữ cấu trúc đệ quy:** Có thể nâng ngưỡng bằng `sys.setrecursionlimit(10000)` (chỉ dùng khi biết chắc dữ liệu tối đa vài nghìn dòng) hoặc áp dụng kỹ thuật **chia để trị (Binary Recursion)** chia đôi đoạn `[left, right]` để giảm độ sâu call stack từ $O(n)$ xuống còn $O(\log_2 n)$ (với 5.000 phần tử độ sâu stack chỉ khoảng 13 tầng).

---

## 6. Bảng dữ liệu kiểm thử (Test Cases)

Danh sách mẫu `L = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]`, danh sách dài `L600 = ["MM0001", ..., "MM0600"]`.

| STT | Bẫy phủ | Hàm gọi & Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thực tế | Đánh giá |
| :---: | :---: | :--- | :--- | :--- | :---: |
| 1 | Thường | `search_message(L, "MM2403")` | `"Tìm thấy MM2403 ở dòng 3."` | `"Tìm thấy MM2403 ở dòng 3."` | Đạt |
| 2 | Bẫy 1 | `search_message(L, "mm2405 ")` | `"Tìm thấy MM2405 ở dòng 5."` | `"Tìm thấy MM2405 ở dòng 5."` | Đạt |
| 3 | Bẫy 2 | `search_message(L, "MM2402")` | `"Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng)."` | `"Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng)."` | Đạt |
| 4 | Thường | `search_message(L, "MM9999")` | `"Không tìm thấy giao dịch MM9999."` | `"Không tìm thấy giao dịch MM9999."` | Đạt |
| 5 | Bẫy 3 | `search_message([], "MM2401")` | `"Không tìm thấy giao dịch MM2401."` | `"Không tìm thấy giao dịch MM2401."` | Đạt |
| 6 | Bẫy 4 | `search_message(L, "   ")` | `"Mã giao dịch trống, vui lòng nhập lại."` | `"Mã giao dịch trống, vui lòng nhập lại."` | Đạt |
| 7 | Bẫy 5 | `search_message(L600, "MM0600")` | `"Tìm thấy MM0600 ở dòng 600."` | `"Tìm thấy MM0600 ở dòng 600."` | Đạt |

---

## 7. Phân tích độ phức tạp (Big-O) và số lời gọi hàm

Gọi $n$ là số lượng giao dịch trong `codes`:

| Hàm | Thời gian (Time) | Bộ nhớ phụ (Auxiliary Space) | Giải thích |
| :--- | :---: | :---: | :--- |
| `find_transaction` | $O(n)$ | $O(n)$ | Tệ nhất duyệt qua $n$ phần tử; call stack sâu tối đa $n$ tầng. |
| `count_matches` | $O(n)$ | $O(n)$ | Luôn duyệt toàn bộ $n$ phần tử; call stack sâu $n$ tầng. |
| `search_message` | $O(n)$ | $O(n)$ | Gọi tuần tự tối đa 2 hàm đệ quy bậc $O(n)$, giải phóng stack xong hàm 1 mới gọi hàm 2. |

**Tổng số lời gọi hàm đệ quy của `search_message(codes, target)`:**
* **Trường hợp mã trống (`normalize(target) == ""`):** `0` lời gọi đệ quy.
* **Trường hợp không tìm thấy (`first_index == -1`):** `find_transaction` gọi $n + 1$ lần (từ `index = 0` đến `index = n`), không gọi `count_matches` $ightarrow$ tổng **$n + 1$ lời gọi**.
* **Trường hợp tìm thấy tại chỉ số $k$ ($0 \le k < n$):** `find_transaction` gọi $k + 1$ lần (từ `0` đến `k`), sau đó `count_matches` gọi $n + 1$ lần (từ `0` đến `n`) $ightarrow$ tổng **$(k + 1) + (n + 1) = n + k + 2$ lời gọi** (tối đa $2n + 1$ lời gọi khi mã nằm ở cuối danh sách).
