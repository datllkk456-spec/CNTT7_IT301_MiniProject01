
"""Phần 2 (AI-2): ba hàm do trợ lý AI viết cho báo cáo cuối ngày."""

def ai_tong_kwh(ds_phien):
    """Yêu cầu gửi AI: tổng kWh của mọi phiên."""
    tong = 0
    for phien in ds_phien:
        tong += phien["kwh"]
    return tong


def ai_bo_phien_xong(ds_phien):
    """Yêu cầu gửi AI: trả về list các phiên chưa xong."""
    for phien in ds_phien:
        if phien["trang_thai"] == "xong":
            ds_phien.remove(phien)
    return ds_phien


def ai_dem_luot(ds_bien_so):
    """Yêu cầu gửi AI: đếm số lượt sạc."""
    ket_qua = []
    for bs in ds_bien_so:
        if bs not in [cap[0] for cap in ket_qua]:
            ket_qua.append((bs, ds_bien_so.count(bs)))
    return ket_qua


def bo_phien_xong(ds_phien):
    """Bản sửa: đúng yêu cầu, O(n), không sửa ds_phien."""
    ket_qua = []

    for phien in ds_phien:
        if phien["trang_thai"] != "xong":
            ket_qua.append(phien)

    return ket_qua
