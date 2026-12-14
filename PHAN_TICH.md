# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Nguyễn Duy Đạt
- **Lớp:** K25-CNTT7
- **Link repository:** ...
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** CPU: ...; Windows ...; Python ...

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue`: hàng ưu tiên và hàng thường | Thêm xe `enqueue`: O(1); lấy xe `dequeue`: O(1) | Đảm bảo xe được phục vụ theo thứ tự đến trước, phục vụ trước (FIFO). | Dùng list và `pop(0)` vì phải dịch chuyển các phần tử, mất O(n). |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` kết hợp biến đếm số lượt ưu tiên liên tiếp | Kiểm tra và lấy xe: O(1) | Dễ kiểm soát số xe ưu tiên được gọi liên tiếp, tránh để xe thường phải chờ quá lâu. | Dùng một hàng đợi chung vì khó tách hai nhóm và kiểm soát lượt gọi. |
| Xe rời hàng chờ (FR-07) | Hai `LinkedQueue` | Tìm và xoá xe: O(n) | Có thể tìm xe theo biển số và cập nhật liên kết giữa các Node khi xoá. | Dùng list vì việc xoá giữa danh sách cũng O(n), đồng thời không tận dụng được cấu trúc hàng đợi liên kết đã xây dựng. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List lưu lịch sạc và hai `LinkedStack` lưu lịch sử thao tác | Thêm/xoá lịch: O(n); push/pop Stack: O(1) | Stack phù hợp với cơ chế LIFO: thao tác gần nhất được hoàn tác hoặc làm lại trước. | Chỉ dùng một Stack vì không thể quản lý riêng lịch sử hoàn tác và làm lại. |
| Danh sách 5 xe vừa gọi (FR-06) | `deque(maxlen=5)` | Thêm xe: O(1); lấy danh sách: O(1) nếu chỉ truy cập hoặc duyệt tối đa 5 phần tử | Tự động loại xe cũ nhất khi thêm xe mới vượt quá 5 phần tử. | Dùng list phải tự kiểm tra và xoá phần tử cũ khi vượt quá 5 xe. |
| Tính tiền theo bậc (FR-08) | List các mức giá kết hợp đệ quy | Tính tiền: O(k), với k là số bậc giá | Dễ biểu diễn các mức giá và tính lần lượt từng bậc bằng đệ quy. | Dùng nhiều câu lệnh điều kiện riêng lẻ vì khó mở rộng khi thay đổi số bậc giá. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Thêm Node vào cuối hàng đợi bằng con trỏ `tail`, không cần duyệt danh sách. |
| LinkedQueue.dequeue | O(1) | Lấy Node đầu hàng đợi bằng con trỏ `head` và cập nhật lại `head`. |
| LinkedQueue.roi_hang | O(n) | Phải duyệt tối đa n Node để tìm xe cần xoá. |
| LichSac.huy_lich | O(n) | Phải tìm vị trí biển số trong list trước khi xoá lịch. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Phải chèn lại lịch vào vị trí cũ trong list, có thể cần dịch chuyển các phần tử. |
| TramSac.xe_den | O(n) | Phải kiểm tra biển số trùng trong các hàng chờ trước khi thêm xe. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra số lượt ưu tiên và lấy xe ở đầu một trong hai hàng đợi. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
(Dán nguyên bảng kết quả in ra từ chức năng 10 tại đây)
```

**Nhận xét:**

Khi n tăng gấp đôi, thời gian của thao tác trên list thường tăng khoảng 4 lần vì `pop(0)` phải dịch chuyển các phần tử còn lại sau mỗi lần xoá. Trong khi đó, thời gian của LinkedQueue và deque thường tăng khoảng 2 lần vì mỗi thao tác lấy phần tử đầu hàng đợi có độ phức tạp O(1). Kết quả thực tế có thể chênh lệch do CPU và môi trường chạy chương trình. Vì vậy, VoltGo nên sử dụng LinkedQueue hoặc deque cho các thao tác lấy xe ở đầu hàng đợi thay vì dùng list với `pop(0)`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua từng phiên sạc và cộng kWh, mỗi phần tử chỉ được xử lý một lần. |
| ai_bo_phien_xong | Sai | O(n) | Xoá phần tử khỏi list ngay trong lúc duyệt có thể làm bỏ qua phần tử kế tiếp nếu hai phiên đã xong nằm cạnh nhau. Hàm còn làm thay đổi danh sách ban đầu. |
| ai_dem_luot | Đúng về kết quả | O(n²) | Đếm số lượt theo từng biển số nhưng sử dụng cách duyệt và đếm lặp lại nhiều lần, khiến thời gian tăng theo bình phương số phiên sạc. |
