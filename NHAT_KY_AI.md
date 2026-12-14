# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | [Dán link chia sẻ cuộc trò chuyện tại đây] | AI-1: Hoàn thiện `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`; AI-2: kiểm tra và sửa `ai_thong_ke.py`. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | 3 phiên có kWh lần lượt là 10, 20, 30. Kết quả mong đợi: 60. | Hàm tính đúng tổng kWh, duyệt danh sách một lần, độ phức tạp O(n). |
| `ai_bo_phien_xong` | Sửa | Hai phiên liên tiếp có trạng thái `"xong"` và một phiên `"dang_sac"`. Hàm có thể bỏ sót một phiên `"xong"` do xóa phần tử trong lúc duyệt. | Làm thay đổi danh sách đầu vào và có thể bỏ sót phần tử. |
| `ai_dem_luot` | Sửa | Danh sách `["51K-111.11", "51K-222.22", "51K-111.11"]`. Kết quả mong đợi: `[("51K-111.11", 2), ("51K-222.22", 1)]`. | Kết quả đếm đúng nhưng sử dụng `count()` và comprehension nhiều lần, độ phức tạp O(n²). Có thể tối ưu bằng dictionary để đếm trong một lần duyệt và giữ thứ tự xuất hiện đầu tiên. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

**Trường hợp: Hàm `ai_bo_phien_xong()` trong file `ai_thong_ke.py`.**

Đoạn mã có vấn đề:

```python
for phien in ds_phien:
    if phien["trang_thai"] == "xong":
        ds_phien.remove(phien)
return ds_phien
```

**Lỗi phát hiện:**

Hàm xóa phần tử trực tiếp trong danh sách trong khi đang duyệt. Khi hai phiên có trạng thái `"xong"` nằm cạnh nhau, sau khi xóa phiên đầu tiên, phần tử tiếp theo bị dịch chuyển và có thể bị bỏ qua.

**Dữ liệu thử:**

```python
ds = [
    {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
    {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"},
    {"bien_so": "51K-333.33", "kwh": 30, "trang_thai": "dang_sac"}
]
```

Kết quả mong đợi là chỉ còn phiên `"dang_sac"`, đồng thời danh sách ban đầu không bị thay đổi.

**Cách sửa:**

Tạo danh sách kết quả mới và chỉ thêm những phiên có trạng thái khác `"xong"`:

```python
def bo_phien_xong(ds_phien):
    ket_qua = []

    for phien in ds_phien:
        if phien["trang_thai"] != "xong":
            ket_qua.append(phien)

    return ket_qua
```

**Kết luận:** Hàm mới duyệt danh sách một lần, có độ phức tạp O(n), không sửa danh sách đầu vào và không bỏ sót phần tử.
