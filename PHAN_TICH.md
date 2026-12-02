# Phân tích và thiết kế: số cách chọn hộp quà

Ký hiệu: C(n, k) là số cách chọn k hộp trong n hộp.

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n`, `k`: số nguyên `int` | Số nguyên là số cách chọn, ví dụ C(5, 2) = 10, C(6, 3) = 20 | Bẫy 1, chọn hết hoặc không chọn: `(10, 10)` ra 1, `(7, 0)` ra 1. Bẫy 2, k ngoài khoảng: `(4, 6)` ra 0, `(4, -1)` ra 0. Bẫy 4, kết quả rất lớn: `(300, 150)` ra số nguyên 89 chữ số, tính bằng số nguyên nên không sai số, nhưng quá chậm với giải pháp này. Bẫy 5: không dùng được cho 40 hộp trở lên (quá chậm) |
| `choose_count_v2(n, k)` | `n`, `k`: số nguyên `int` | Cùng kết quả với `choose_count_v1` | Giống `choose_count_v1`, riêng bẫy 4 và 5: `(40, 20)` ra 137846528820 và `(300, 150)` ra số 89 chữ số trong khoảng 8 ms, không báo `RecursionError` |
| `prize_message(n, k)` | `n`, `k`: số nguyên `int` | Chuỗi `Có <số cách> cách chọn <k> ô trong <n> ô.`, ví dụ `"Có 10 cách chọn 2 ô trong 5 ô."` | Bẫy 1: `(10, 10)` ra `"Có 1 cách chọn 10 ô trong 10 ô."`. Bẫy 2: `(4, 6)` ra `"Không đủ ô: cần chọn 6 ô nhưng chỉ có 4 ô."`. Bẫy 3, `n` hoặc `k` từ 0 trở xuống: `(0, 1)`, `(5, 0)`, `(-3, 2)` ra `"Dữ liệu trò chơi không hợp lệ."`. Bẫy 4 và 5: `(40, 20)` ra `"Có 137846528820 cách chọn 20 ô trong 40 ô."`, `(300, 150)` ra thông báo có số 89 chữ số |

Lưu ý: `prize_message(7, 0)` báo dữ liệu không hợp lệ vì đề coi k từ 0 trở xuống là sai, trong khi hai hàm đếm vẫn trả về 1 cho C(7, 0).

## 2. Giải pháp 1: đệ quy thường

Ý tưởng: xét hộp cuối cùng. Nếu chọn nó thì còn phải chọn k - 1 hộp trong n - 1 hộp còn lại; nếu không chọn nó thì chọn k hộp trong n - 1 hộp. Cộng hai trường hợp: C(n, k) = C(n-1, k-1) + C(n-1, k).

Minh họa trên ví dụ ở mục 1 (5 hộp chọn 2): chọn hộp cuối, còn chọn 1 hộp trong 4 hộp, có C(4, 1) = 4 cách; không chọn hộp cuối, chọn 2 hộp trong 4 hộp, có C(4, 2) = 6 cách. Tổng 4 + 6 = 10 cách.

Mã giả:

```
choose_count_v1(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    nếu k == 0 hoặc k == n: trả về 1
    trả về choose_count_v1(n-1, k-1) + choose_count_v1(n-1, k)
```

Ba câu hỏi kiểm tra:

1. Trường hợp cơ sở: k ngoài khoảng 0..n thì trả về 0; k bằng 0 hoặc k bằng n thì trả về 1.
2. Phần ghép: cộng kết quả của hai bài toán nhỏ hơn, C(n-1, k-1) và C(n-1, k).
3. Tiến về cơ sở: mỗi lần gọi n giảm 1, đồng thời k giảm 1 hoặc giữ nguyên, tức là k hoặc n - k giảm 1. Đến một lúc k = 0 hoặc k = n (hoặc ra ngoài khoảng) thì dừng.

Độ sâu call stack lớn nhất: n lời gọi (mỗi tầng giảm n đi 1 và chuỗi dừng khi k hoặc n - k về 0, nên không quá n tầng). Với n = 300 là 300 tầng, chưa chạm giới hạn mặc định khoảng 1.000 của Python.

## 3. Giải pháp 2: đệ quy có nhớ kết quả (`lru_cache`)

Ý tưởng: dùng đúng công thức đệ quy của giải pháp 1, nhưng đặt `@lru_cache(maxsize=None)` lên hàm đệ quy để mỗi cặp (n, k) chỉ tính một lần; lần sau gặp lại thì lấy kết quả đã nhớ. Cách này loại bỏ các bài toán con bị tính lặp lại.

Minh họa trên ví dụ ở mục 1 (5 hộp chọn 2): C(3, 1) và C(2, 1) bị gọi nhiều lần ở giải pháp 1, còn ở giải pháp 2 lần đầu tính xong thì được lưu, các lần sau lấy ngay. Toàn bộ chỉ có 11 cặp (n, k) khác nhau.

Mã giả:

```
nhớ_kết_quả = bảng rỗng
choose_memo(n, k):
    nếu (n, k) đã có trong nhớ_kết_quả: trả về giá trị đã lưu
    nếu k < 0 hoặc k > n: kết quả = 0
    ngược lại nếu k == 0 hoặc k == n: kết quả = 1
    ngược lại: kết quả = choose_memo(n-1, k-1) + choose_memo(n-1, k)
    lưu kết quả vào nhớ_kết_quả rồi trả về
```

Ba câu hỏi kiểm tra: giống giải pháp 1 (cơ sở, phần ghép, cách tiến về cơ sở không đổi); điểm khác là có thêm bước tra bảng nhớ trước khi gọi tiếp.

Độ sâu call stack lớn nhất: n tầng, giống giải pháp 1. Nếu n lên tới khoảng 1.000 trở lên thì sẽ gặp `RecursionError`; bản đồ tối đa 300 hộp nên không lo.

## 4. Đo thời gian và số lời gọi

Cách đo: `timeit`, k = n / 2; giải pháp 1 lấy lần nhanh nhất trong 7 lần đo, giải pháp 2 lấy trung bình của 200 lần mỗi đợt (lấy đợt nhanh nhất trong 7 đợt) và xóa bảng nhớ (`cache_clear`) trước mỗi lần chạy để đo công bằng. Số lời gọi GP1 đếm bằng một biến đếm; số lời gọi GP2 lấy từ `cache_info()` bằng `hits + misses` (số trong ngoặc là `misses`, tức số bài toán con thực sự được tính).

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| n = 16, k = 8 | 0,0013 | 0,000012 | 25.739 | 129 (80 tính thật) |
| n = 18, k = 9 | 0,0049 | 0,000016 | 97.239 | 163 (99 tính thật) |
| n = 20, k = 10 | 0,0186 | 0,000020 | 369.511 | 201 (120 tính thật) |
| n = 22, k = 11 | 0,0709 | 0,000024 | 1.410.863 | 243 (143 tính thật) |

Phiên bản Python và máy đo: Python 3.12.3, máy ảo Linux (container).

Nhận xét:

- Giải pháp 1: số lời gọi bằng 2 × C(n, k) - 1 (ví dụ n = 20: 2 × 184.756 - 1 = 369.511). Mỗi lần n tăng 2 thì số lời gọi và thời gian tăng khoảng 3,8 lần, tức tăng theo cấp số nhân. Đo thêm một lần: n = 30, k = 15 mất khoảng 16,7 giây; n = 40, k = 20 sẽ cần cỡ 4 giờ (ước tính), và n = 300 thì không bao giờ xong.
- Giải pháp 2: số bài toán con tính thật là k × (n - k) + n (ví dụ n = 22: 11 × 11 + 22 = 143), tăng chậm theo bình phương. Với n = 300, k = 150 đo được 22.800 bài toán con, 45.001 lời gọi, khoảng 8 ms. Với n = 40, k = 20: 440 bài toán con, khoảng 0,1 ms.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | Cỡ C(n, k) lời gọi, tức tăng theo cấp số nhân theo n (k = n/2 cỡ 2^n chia căn n) | O(n × k): mỗi cặp (n, k) tính một lần, mỗi lần chỉ một phép cộng |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(n) cho call stack | O(n × k) cho bảng nhớ cộng O(n) call stack |
| Kết quả đo | n = 22: 0,0709 giây, hơn 1,4 triệu lời gọi; n = 40 cỡ 4 giờ | n = 22: 0,000024 giây, 243 lời gọi; n = 300: khoảng 8 ms |
| Dễ đọc, dễ bảo trì | Rất dễ đọc, đúng như công thức; không tốn bộ nhớ thêm | Gần như y hệt giải pháp 1, chỉ thêm một dòng `@lru_cache`; dễ bảo trì. Bảng nhớ nằm lại trong bộ nhớ (xóa bằng `cache_clear()` nếu cần) |
| Phù hợp với bối cảnh | Không: màn hình đứng yên với 40 hộp, bản đồ 300 hộp không thể xong trong 2 giây | Có: 300 hộp chọn 150 mất khoảng 8 ms (đề cho 2 giây); chỉ lưu khoảng 22.800 giá trị |

Giải pháp được chọn và lý do: chọn **giải pháp 2** cho `prize_message`. Thứ nhất, nó đáp ứng được bản đồ 300 hộp chọn 150 trong khoảng 8 ms, trong khi giải pháp 1 cần số lời gọi cỡ 10^89. Thứ hai, nó dùng đúng công thức đệ quy dễ hiểu của giải pháp 1, chỉ thêm việc nhớ kết quả, nên vẫn dễ đọc và dễ bảo trì. Thứ ba, cái giá phải trả là khoảng 22.800 mục trong bảng nhớ và độ sâu đệ quy bằng n, đều chấp nhận được với n ≤ 300. Giải pháp 1 vẫn giữ lại để đối chiếu kết quả khi n nhỏ.

## 6. Chạy tay: 5 hộp chọn 2

Giải pháp 1, cây lời gọi (dấu `*` đánh dấu bài toán con bị tính lặp lại):

```
C(5,2) = 10
├─ C(4,1) = 4
│   ├─ C(3,0) = 1
│   └─ C(3,1) = 3
│       ├─ C(2,0) = 1
│       └─ C(2,1) = 2
│           ├─ C(1,0) = 1
│           └─ C(1,1) = 1
└─ C(4,2) = 6
    ├─ C(3,1) = 3 *
    │   ├─ C(2,0) = 1 *
    │   └─ C(2,1) = 2 *
    │       ├─ C(1,0) = 1 *
    │       └─ C(1,1) = 1 *
    └─ C(3,2) = 3
        ├─ C(2,1) = 2 *
        │   ├─ C(1,0) = 1 *
        │   └─ C(1,1) = 1 *
        └─ C(2,2) = 1
```

Giải pháp 2, thứ tự gọi (lời gọi nào đã có trong bảng nhớ thì trả về ngay, không gọi tiếp):

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | Gọi C(5,2), tách thành C(4,1) và C(4,2) | Gọi C(5,2), tính mới, tách thành C(4,1) và C(4,2) |
| 2 | C(4,1) tách thành C(3,0) = 1 và C(3,1) | C(4,1) tính mới; C(3,0) = 1 tính mới; C(3,1) tính mới |
| 3 | C(3,1) tách thành C(2,0) = 1 và C(2,1); C(2,1) = C(1,0) + C(1,1) = 2 | C(2,0), C(2,1), C(1,0), C(1,1) đều tính mới, lưu vào bảng nhớ |
| 4 | C(4,1) = 1 + 3 = 4 | C(4,1) = 1 + 3 = 4 |
| 5 | C(4,2) tách thành C(3,1) (tính lại cả nhánh 5 lời gọi) và C(3,2) | C(4,2) tính mới; C(3,1) **lấy từ bảng nhớ** (lần gọi trùng thứ 1) |
| 6 | C(3,2) tách thành C(2,1) (tính lại cả nhánh 3 lời gọi) và C(2,2) = 1 | C(3,2) tính mới; C(2,1) **lấy từ bảng nhớ** (lần gọi trùng thứ 2); C(2,2) = 1 tính mới |
| 7 | C(4,2) = 3 + 3 = 6; C(5,2) = 4 + 6 = 10 | C(4,2) = 3 + 3 = 6; C(5,2) = 4 + 6 = 10 |

Bảng giá trị đã nhớ ở giải pháp 2 (11 mục): C(1,0) = 1, C(1,1) = 1, C(2,0) = 1, C(2,1) = 2, C(2,2) = 1, C(3,0) = 1, C(3,1) = 3, C(3,2) = 3, C(4,1) = 4, C(4,2) = 6, C(5,2) = 10.

Bài toán con bị tính lặp lại; tổng số lời gọi:

- Giải pháp 1: C(3,1) tính 2 lần, C(2,1) tính 3 lần, C(2,0) tính 2 lần, C(1,0) và C(1,1) mỗi cái tính 3 lần. Trong 11 bài toán con khác nhau, tổng cộng có **19 lời gọi**, tức 8 lời gọi là tính lặp.
- Giải pháp 2: mỗi bài toán con chỉ tính một lần, tổng cộng **13 lời gọi** (11 lần tính mới và 2 lần lấy từ bảng nhớ), khớp với `cache_info()` đo được: `hits=2, misses=11`.
