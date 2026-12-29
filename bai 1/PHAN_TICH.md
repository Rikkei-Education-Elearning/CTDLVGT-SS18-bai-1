# Phân tích — Nguyễn Kim Price Filter CLI

## Dữ liệu và luồng

Mỗi dòng danh mục là `(giá_nguyên, mã, tên)` và danh mục luôn tăng theo giá, sau đó theo mã. Chức năng 1 nhận danh mục, in từng dòng đánh số từ 1 và `Có n sản phẩm`. Chức năng 2 nhận lựa chọn lọc cùng một hoặc hai giá, trả lát cắt đã lọc; lựa chọn 1 bao gồm cả hai đầu, lựa chọn 2 chỉ nhỏ hơn mốc, lựa chọn 3 bao gồm mốc. Chức năng 3 nhận ngân sách và in sản phẩm đắt nhất không vượt ngân sách cùng sản phẩm rẻ nhất vượt ngân sách; mỗi phía không có kết quả thì in `không có`. Chức năng 4 nhận giá, mã, tên; kiểm tra cả ba trước khi chèn theo (giá, mã) và báo vị trí bắt đầu từ 1. Chức năng 5 kết thúc.

Luồng: tạo danh mục → lặp menu → đọc lựa chọn → gọi hàm nghiệp vụ → in kết quả; lỗi nhập liệu được bắt tại menu, in `Lỗi:` và quay lại menu. Khoảng ngược báo lỗi, khoảng hợp lệ nhưng không có hàng in `Có 0 sản phẩm`. Ngân sách thấp hơn mọi giá chỉ thiếu gợi ý vừa túi tiền; ngân sách cao hơn mọi giá chỉ thiếu gợi ý vượt ngân sách; danh mục rỗng thì cả hai thiếu. Thêm mã trùng hoặc dữ liệu sai không làm thay đổi danh mục.

## Mốc bisect

Với tuple `(giá, mã, tên)`, mốc `(p,)` so sánh nhỏ hơn mọi tuple sản phẩm có cùng giá vì tuple ngắn hơn khi phần tiền tố bằng nhau. Vì vậy `bisect_left(catalog, (p,))` đứng trước nhóm giá p.

| Mốc p | `bisect_left((p,))` | Ý nghĩa |
|---:|---:|---|
| 3.990.000 | 1 | đầu nhóm NK1002/NK1005 |
| 4.000.000 | 3 | đầu nhóm giá lớn hơn 3.990.000 |
| 8.990.000 | 4 | đầu nhóm NK1004/NK1008 |
| 9.000.000 | 6 | đầu nhóm giá lớn hơn 8.990.000 |

Khoảng đóng `[a,b]` lấy từ `bisect_left((a,))` tới `bisect_left((b+1,))`: mọi giá là số nguyên nên b+1 đứng ngay sau toàn bộ sản phẩm giá b. `bisect_right(catalog, (b,))` không giải quyết đúng ranh giới vì `(b,)` nhỏ hơn mọi tuple `(b, mã, tên)`; `bisect_right` sẽ chèn sau phần tử bằng chính tuple ngắn (không có phần tử như vậy), tức vẫn ở đầu nhóm b và loại mất sản phẩm giá đúng b.

## Độ phức tạp

Tìm biên/gợi ý dùng tìm kiếm nhị phân O(log n), cộng O(k) để tạo lát cắt k kết quả. Chèn tìm vị trí O(log n), sau đó dịch phần tử trong list O(n); tổng O(n). Kiểm tra mã trùng hiện dùng O(n).
