# Phân tích và thiết kế: kiểm tra mã vận đơn trùng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `has_duplicate_v1(codes)` | `codes`: `list[str]`, mỗi phần tử là một mã vận đơn, có thể viết thường hoặc thừa khoảng trắng; độ dài n từ 0 đến 100.000 | `bool`: `True` nếu có ít nhất hai mã bằng nhau sau `normalize_code`, ngược lại `False`. Ví dụ lô 5 mã `SPX0001..SPX0005` → `False` | Bẫy 1 `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]` → `True`; Bẫy 2 `["SPX0009", "SPX0001", "SPX0002", "SPX0009"]` → `True`; Bẫy 3: `codes` giữ nguyên thứ tự và cách viết; Bẫy 4: `[]` → `False`, `["SPX0001"]` → `False`; Bẫy 5: 100.000 mã không trùng → `False` (nhưng chậm, xem mục 4) |
| `has_duplicate_v2(codes)` | Như trên | Như trên (cùng kết quả với v1 cho mọi dữ liệu) | Giống hệt v1 ở cả 5 bẫy; Bẫy 5 → `False` trong khoảng 0,02 giây |
| `print_check_message(codes)` | Như trên | `str`: `"Không có mã trùng, in n vận đơn."` (n = `len(codes)`) hoặc `"Phát hiện mã vận đơn trùng, dừng in."` | Bẫy 1, 2 → `"Phát hiện mã vận đơn trùng, dừng in."`; Bẫy 3: `codes` giữ nguyên; Bẫy 4: `[]` → `"Chưa có vận đơn để in."`, `["SPX0001"]` → `"Không có mã trùng, in 1 vận đơn."`; Bẫy 5 → `"Không có mã trùng, in 100000 vận đơn."` trong dưới 3 giây |

## 2. Giải pháp 1 — So từng cặp (vét cạn)

Ý tưởng: chuẩn hóa mọi mã vào một list mới (không đụng tới `codes`). Lấy lần lượt từng mã ở vị trí `i` và so với mọi mã ở vị trí `j > i`; chỉ cần một cặp bằng nhau là trả về `True` ngay. Duyệt hết mọi cặp mà không thấy cặp nào bằng nhau thì trả về `False`.

Minh họa trên ví dụ ở mục 1 (`["SPX0001", " spx0002", "SPX0003", "SPX0002 "]`):

- Chuẩn hóa: `["SPX0001", "SPX0002", "SPX0003", "SPX0002"]`.
- i = 0: so `SPX0001` với `SPX0002`, `SPX0003`, `SPX0002` → khác cả ba.
- i = 1: so `SPX0002` với `SPX0003` → khác; so `SPX0002` với `SPX0002` → **bằng** → trả về `True` (sau 5 lần so sánh).

Mã giả:

```
HÀM has_duplicate_v1(codes):
    normalized ← [normalize_code(c) với mỗi c trong codes]
    n ← độ dài normalized
    VỚI i từ 0 đến n - 1:
        VỚI j từ i + 1 đến n - 1:
            NẾU normalized[i] = normalized[j]:
                TRẢ VỀ True
    TRẢ VỀ False
```

## 3. Giải pháp 2 — Sắp xếp bản sao rồi so hai mã kề nhau

Ý tưởng: tạo một bản sao gồm các mã đã chuẩn hóa và sắp xếp bản sao đó (`sorted` trả về list mới, `codes` giữ nguyên). Sau khi sắp xếp, các mã bằng nhau chắc chắn đứng cạnh nhau, nên chỉ cần một lượt duyệt so mỗi mã với mã ngay sau nó. Cách này khác với "so mã kề nhau trong list gốc" (cách bị bẫy 2 bắt lỗi) vì việc so kề được làm trên list **đã sắp xếp**.

Minh họa trên ví dụ ở mục 1:

- Chuẩn hóa: `["SPX0001", "SPX0002", "SPX0003", "SPX0002"]`.
- Sắp xếp bản sao: `["SPX0001", "SPX0002", "SPX0002", "SPX0003"]`.
- So `SPX0001` với `SPX0002` → khác; so `SPX0002` với `SPX0002` → **bằng** → trả về `True`.
- `codes` vẫn là `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]`.

Mã giả:

```
HÀM has_duplicate_v2(codes):
    sorted_codes ← SẮP XẾP([normalize_code(c) với mỗi c trong codes])   // list mới
    VỚI i từ 0 đến độ dài sorted_codes - 2:
        NẾU sorted_codes[i] = sorted_codes[i + 1]:
            TRẢ VỀ True
    TRẢ VỀ False

HÀM print_check_message(codes):
    NẾU codes rỗng:
        TRẢ VỀ "Chưa có vận đơn để in."
    NẾU has_duplicate_v2(codes):
        TRẢ VỀ "Phát hiện mã vận đơn trùng, dừng in."
    TRẢ VỀ "Không có mã trùng, in " + độ dài codes + " vận đơn."
```

## 4. Đo thời gian bằng timeit

Dữ liệu: n mã không trùng `SPX000000, SPX000001, …` (trường hợp xấu nhất — phải xét hết lô). Mỗi ô là giá trị nhỏ nhất của `timeit.repeat(lambda: f(codes), number=1, repeat=3)`.

```python
import timeit
from van_don import has_duplicate_v1, has_duplicate_v2

for n in (1000, 2000, 4000):
    codes = [f"SPX{i:06d}" for i in range(n)]
    t1 = min(timeit.repeat(lambda: has_duplicate_v1(codes), number=1, repeat=3))
    t2 = min(timeit.repeat(lambda: has_duplicate_v2(codes), number=1, repeat=3))
    print(n, t1, t2)
```

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---|---|---|
| 1.000 | 0,0162 | 0,000114 |
| 2.000 | 0,0606 | 0,000222 |
| 4.000 | 0,2429 | 0,000559 |

Nhận xét: khi n gấp đôi, thời gian giải pháp 1 tăng khoảng **4 lần** (0,0162 → 0,0606 → 0,2429), đúng với O(n²); giải pháp 2 tăng khoảng **2 lần** (hơi hơn 2 một chút vì thành phần log n), đúng với O(n log n). Ngoại suy cho n = 100.000 (gấp 25 lần 4.000): giải pháp 1 cần khoảng 0,2429 × 25² ≈ **150 giây**, vượt xa giới hạn 3 giây; giải pháp 2 đo thực tế với 100.000 mã chỉ mất khoảng **0,017 giây**.

Phiên bản Python và máy đo: Python 3.13.18, Linux x86_64 (kernel 6.18), CPU Intel Xeon @ 2,10 GHz.

## 5. So sánh

| Tiêu chí | Giải pháp 1 (so từng cặp) | Giải pháp 2 (sắp xếp + so kề) |
|---|---|---|
| Thời gian (Big-O) | O(n²) — tối đa n(n−1)/2 lần so sánh | O(n log n) cho sắp xếp + O(n) cho lượt so kề → O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) cho list đã chuẩn hóa (có thể giảm còn O(1) nếu chuẩn hóa ngay trong vòng lặp, nhưng khi đó gọi `normalize_code` tới n² lần, còn chậm hơn) | O(n) cho bản sao đã chuẩn hóa và sắp xếp |
| Kết quả đo | 0,24 giây với n = 4.000; ước tính ~150 giây với n = 100.000 | 0,00056 giây với n = 4.000; 0,017 giây với n = 100.000 |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu, đúng với cách nghĩ trực giác "so mọi cặp"; hai vòng lặp lồng nhau | Cũng ngắn gọn; cần hiểu một ý then chốt: "sau khi sắp xếp, mã trùng đứng cạnh nhau" — nên ghi rõ trong chú thích |
| Phù hợp với bối cảnh | Không đạt yêu cầu 3 giây cho lô 100.000 vận đơn; chỉ dùng được cho lô nhỏ hoặc làm phương án đối chiếu khi kiểm thử | Đáp ứng thoải mái yêu cầu 3 giây (nhanh hơn ~170 lần giới hạn), không sửa list gốc, không dùng `set`/`dict` |

Giải pháp được chọn và lý do: **chọn giải pháp 2** cho `print_check_message`.

- **Thời gian quyết định:** với lô 100.000 vận đơn, giải pháp 1 mất cỡ 150 giây (O(n²)), máy in phải chờ hơn hai phút; giải pháp 2 mất khoảng 0,017 giây (O(n log n)), nằm rất xa dưới mức 3 giây.
- **Bộ nhớ như nhau:** cả hai đều tốn O(n) bộ nhớ phụ; với 100.000 chuỗi ngắn, phần này chỉ vài MB, nên giải pháp 2 không phải đánh đổi gì về bộ nhớ.
- **Đúng các ràng buộc:** `sorted` tạo list mới nên `codes` giữ nguyên thứ tự và cách viết (bẫy 3); việc so kề làm trên list đã sắp xếp nên không bỏ sót mã trùng ở hai đầu (bẫy 2).
- **Độ dễ đọc:** chỉ kém giải pháp 1 một chút, và đã được bù bằng chú thích ở đầu hàm.

Giải pháp 1 vẫn được giữ trong `has_duplicate_v1` để đối chiếu kết quả khi kiểm thử (`kiem_tra.py` mục "hai giải pháp cho cùng kết quả").

## 6. Chạy tay

Lô ở bẫy 2: `codes = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]` (các mã đã viết chuẩn, nên chuẩn hóa không làm đổi giá trị).

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | Chuẩn hóa: `normalized = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]`, n = 4 | Chuẩn hóa vào bản sao: `["SPX0009", "SPX0001", "SPX0002", "SPX0009"]` |
| 2 | i = 0, j = 1: `SPX0009` vs `SPX0001` → khác (so sánh thứ 1) | Sắp xếp bản sao bằng `sorted` (Timsort): `["SPX0001", "SPX0002", "SPX0009", "SPX0009"]`. Đếm thực tế bằng cách bọc phép `<`: **8 lần** so sánh hai mã |
| 3 | i = 0, j = 2: `SPX0009` vs `SPX0002` → khác (so sánh thứ 2) | i = 0: `SPX0001` vs `SPX0002` → khác (so sánh kề thứ 1) |
| 4 | i = 0, j = 3: `SPX0009` vs `SPX0009` → **bằng** (so sánh thứ 3) → trả về `True` | i = 1: `SPX0002` vs `SPX0009` → khác (so sánh kề thứ 2) |
| 5 | — | i = 2: `SPX0009` vs `SPX0009` → **bằng** (so sánh kề thứ 3) → trả về `True` |
| Sau khi trả về | `codes` vẫn là `['SPX0009', 'SPX0001', 'SPX0002', 'SPX0009']` | `codes` vẫn là `['SPX0009', 'SPX0001', 'SPX0002', 'SPX0009']` (chỉ bản sao bị sắp xếp) |

Số lần so sánh hai mã: giải pháp 1 **3 lần**; giải pháp 2 **11 lần** (8 lần trong lúc sắp xếp + 3 lần so kề).

Nhận xét: với lô 4 mã này, giải pháp 1 tình cờ thắng vì cặp trùng nằm ngay trong hàng đầu tiên của vòng lặp ngoài (i = 0). Big-O nói về tốc độ tăng khi n lớn trong trường hợp xấu nhất: khi lô không có mã trùng và n = 100.000, giải pháp 1 phải so khoảng 5 tỉ cặp, còn giải pháp 2 chỉ cần khoảng n·log₂n ≈ 1,7 triệu lần so sánh khi sắp xếp cộng 99.999 lần so kề.
