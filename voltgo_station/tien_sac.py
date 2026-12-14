
"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh theo bảng giá bậc thang, tính bằng đệ quy."""
    if kwh < 0 or not isinstance(kwh, int) or isinstance(kwh, bool):
        raise ValueError("kwh phải là số nguyên >= 0")

    if kwh == 0:
        return 0

    if not bang_gia:
        return 0

    so_kwh, don_gia = bang_gia[0]

    if so_kwh is None:
        return kwh * don_gia

    if kwh <= so_kwh:
        return kwh * don_gia

    return so_kwh * don_gia + tien_sac(kwh - so_kwh, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
