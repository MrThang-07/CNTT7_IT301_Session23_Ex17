# Phân tích và thiết kế: đếm bước của ba cách tìm mã lặp

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `dup_pairs` | `codes`: list mã (so sánh bằng được) | `(bool, int)`: có lặp, số phép so hai mã | Rỗng hoặc một mã: `(False, 0)`. Đếm cả phép so tìm thấy (bẫy 1) |
| `dup_sorted` | `codes`: list mã cùng kiểu, sắp thứ tự được | `(bool, int)`: có lặp, số phép so cặp kề | Rỗng hoặc một mã: `(False, 0)`. 200.000 mã xong dưới 2 giây |
| `dup_set` | `codes`: list mã băm được | `(bool, int)`: có lặp, số lần tra tập hợp | Rỗng: `(False, 0)`; một mã: `(False, 1)`. 200.000 mã xong dưới 2 giây |
| `steps_table` | `func`: một trong ba hàm; `sizes`: list số nguyên | `list[(n, số bước)]` trên `list(range(n))` | `sizes` rỗng: `[]` |
| `step_ratios` | `rows`: list `(n, số bước)` | `list[float]`: dòng sau chia dòng trước | Dòng trước 0 bước: bỏ tỉ lệ đó (bẫy 3). Dưới 2 dòng: `[]` |
| `verdict` | `name`: str; `func`; `sizes` | `str`: số bước, tỉ lệ cuối, độ phức tạp | Không có tỉ lệ nào: ghi `chưa đủ số liệu` (bẫy 4) |

Cả ba hàm tìm lặp đều không sửa danh mục.

## 2. Công thức số bước và bảng tính tay

Trường hợp xấu nhất (không có mã lặp):

- `dup_pairs`: (n−1) + (n−2) + ... + 0 = **n(n−1)/2**
- `dup_sorted`: **n − 1** phép so cặp kề (0 khi n = 0)
- `dup_set`: **n** lần tra

| n | dup_pairs | dup_sorted | dup_set |
|---|---|---|---|
| 4 | 4×3/2 = 6 | 3 | 4 |
| 8 | 8×7/2 = 28 | 7 | 8 |
| 16 | 16×15/2 = 120 | 15 | 16 |

Chạy code cho đúng các số trên.

## 3. Giải thuật dup_sorted và lưu đồ

1. Tạo bản sao đã xếp: `ordered = sorted(codes)`. **Bộ đếm không tính bước này.**
2. Đặt `steps = 0`, bắt đầu từ vị trí `i = 1`.
3. Nếu đã hết danh sách, trả `(False, steps)`.
4. Tăng `steps`, so `ordered[i-1]` với `ordered[i]`.
5. Nếu bằng nhau, trả `(True, steps)`; nếu không, tăng `i` và quay lại bước 3.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["ordered = sorted(codes), không đếm"]
    B --> C["steps = 0, i = 1"]
    C --> D{"i < độ dài?"}
    D -- Không --> E(["Trả False, steps"])
    D -- Có --> F["steps = steps + 1"]
    F --> G{"ordered[i-1] == ordered[i]?"}
    G -- Có --> H(["Trả True, steps"])
    G -- Không --> I["i = i + 1"]
    I --> D
```

## 4. Bộ dữ liệu thử

Với các đầu vào dưới đây, kết quả chạy thật trùng kết quả mong đợi.

| Đầu vào | Bẫy | Mong đợi (pairs / sorted / set) | dup_pairs | dup_sorted | dup_set |
|---|---|---|---|---|---|
| `[]` | 2 | (F,0) / (F,0) / (F,0) | (F,0) | (F,0) | (F,0) |
| `["A1"]` | 2 | (F,0) / (F,0) / (F,1) | (F,0) | (F,0) | (F,1) |
| `["A1","B2","A1","C3"]` | 1 | (T,2) / (T,1) / (T,3) | (T,2) | (T,1) | (T,3) |
| `["A1","B2","C3"]` | không lặp | (F,3) / (F,2) / (F,3) | (F,3) | (F,2) | (F,3) |
| `["C3","B2","A1","B2"]` | 1 | (T,5) / (T,2) / (T,4) | (T,5) | (T,2) | (T,4) |
| `[7,7,8,9]` | 1 | (T,1) / (T,1) / (T,2) | (T,1) | (T,1) | (T,2) |
| `list(range(200000))` | 5 | sorted và set xong dưới 2 giây | không chạy (khoảng 2×10¹⁰ phép so) | (F,199999), khoảng 0,014 giây | (F,200000), khoảng 0,014 giây |

Hai bẫy còn lại nằm ở công cụ đọc tỉ lệ:

| Đầu vào | Bẫy | Mong đợi | Chạy thật |
|---|---|---|---|
| `step_ratios([(1,0),(2,1),(4,6)])` | 3 | `[6.0]` | `[6.0]` |
| `verdict("tập hợp", dup_set, [1000])` | 4 | `tập hợp: 1000 bước → chưa đủ số liệu` | đúng như mong đợi |

## 5. Nghiên cứu mở rộng (phiên bản Python 3.13.18, máy đo: máy ảo Linux x86_64, Intel Xeon 2.10GHz, 2 CPU, khoảng 7 GB RAM)

Đo bằng `nghien_cuu.py`: `timeit`, lặp 7 lần, lấy lần nhỏ nhất. Đã chạy hai lượt, kết quả gần nhau; số dưới đây là lượt đầu.

Thời gian (ms):

| n | dup_pairs | dup_sorted | dup_set |
|---|---|---|---|
| 1.000 | 20,79 | 0,054 | 0,047 |
| 2.000 | 88,47 | 0,119 | 0,098 |
| 4.000 | 334,77 | 0,232 | 0,192 |
| 8.000 | 1339,13 | 0,470 | 0,396 |

Tỉ lệ khi n gấp đôi:

| Hàm | Tỉ lệ số bước | Tỉ lệ thời gian | Khớp? |
|---|---|---|---|
| `dup_pairs` | 4,00; 4,00; 4,00 | 4,26; 3,78; 4,00 | Khớp |
| `dup_sorted` | 2,00; 2,00; 2,00 | 2,19; 1,95; 2,02 | Khớp, nhưng chỉ trên danh mục đã xếp sẵn |
| `dup_set` | 2,00; 2,00; 2,00 | 2,08; 1,96; 2,06 | Khớp |

Cả ba hàm đều khớp trên `list(range(n))`, chênh lệch nhỏ là sai số đo.

### Phần việc bộ đếm bỏ qua

`dup_sorted` và `dup_set` có số bước gần bằng nhau nhưng thời gian không bằng nhau: ở n = 8.000 là 0,470 ms so với 0,396 ms. Bộ đếm của `dup_sorted` bỏ qua việc sao chép và xếp danh mục.

Đo riêng `sorted` ở n = 8.000:

| Danh mục | Thời gian | Số phép so khi xếp |
|---|---|---|
| Đã xếp sẵn | 0,045 ms | 7.999 |
| Xáo trộn (`random.Random(1)`) | 1,089 ms | 93.266 |

Bản xáo trộn chậm hơn khoảng 24 lần. Python dùng Timsort: thuật toán này nhận ra các đoạn đã có thứ tự, nên danh mục xếp sẵn chỉ cần n−1 phép so, O(n). Danh mục ngẫu nhiên cần cỡ n log n phép so. Riêng việc xếp bản xáo trộn đã lâu hơn gấp đôi toàn bộ `dup_sorted` trên danh mục xếp sẵn.

Vì vậy `list(range(n))` là trường hợp xấu nhất của **vòng so cặp kề**, nhưng là trường hợp tốt nhất của **bước xếp**.

### Kết luận và đề xuất

- Đếm bước đủ để kết luận độ phức tạp khi bộ đếm tính hết phần việc tăng nhanh nhất theo n, và mỗi bước tốn thời gian gần như không đổi. `dup_pairs` và `dup_set` đáp ứng điều này với dữ liệu đã thử (`dup_set` dựa trên giả thiết tra tập hợp trung bình O(1)).
- Phải đo thời gian khi có phần việc nằm trong thư viện hoặc không được đếm (như `sorted`), khi cần so hai cách có cùng bậc độ phức tạp, hoặc khi chi phí mỗi bước thay đổi.
- Đề xuất cho `dup_sorted`: đếm cả phép so trong lúc xếp (bọc mỗi mã trong một lớp có `__lt__` tăng bộ đếm), và thử trên danh mục xáo trộn.

| n | Tổng phép so (xếp + so kề) | Tỉ lệ |
|---|---|---|
| 1.000 | 9.648 | |
| 2.000 | 21.314 | 2,21 |
| 4.000 | 46.628 | 2,19 |
| 8.000 | 101.265 | 2,17 |

Tỉ lệ lớn hơn 2 và giảm dần, đúng dáng của O(n log n). Số phép so này vẫn không tính việc sao chép và di chuyển phần tử.

### Nguồn đã đọc

- [Python: timeit](https://docs.python.org/3/library/timeit.html): lấy giá trị nhỏ nhất; `timeit` tạm tắt bộ gom rác khi đo.
- [Python: Time complexity of operations on built-in types](https://docs.python.org/3/library/time-complexity.html): tra tập hợp O(1) trung bình, xếp O(n log n), dữ liệu đã xếp chỉ cần O(n) phép so.
- [CPython: listsort.txt](https://chromium.googlesource.com/external/github.com/python/cpython/+/39f6a0489fcc815a578d27dfee2feea003c896f8/Objects/listsort.txt): mô tả Timsort và số phép so theo dạng dữ liệu.
