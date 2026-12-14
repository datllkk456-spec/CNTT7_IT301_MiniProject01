
"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()

            try:
                lua_chon = int(lua_chon)
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
                print()
                continue

            if lua_chon == 0:
                print("Tạm biệt!")
                break

            elif lua_chon == 1:
                bien_so = input("Nhập biển số xe: ")
                pin = input("Nhập mức pin (%): ")

                loai, bs = tram.xe_den(bien_so, pin)

                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")

            elif lua_chon == 2:
                bs = tram.goi_xe()

                if bs is None:
                    print("Không có xe trong hàng chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif lua_chon == 3:
                bien_so = input("Nhập biển số xe cần rời hàng: ")

                if tram.roi_hang(bien_so):
                    print(f"Đã xóa xe {chuan_hoa_bien_so(bien_so)} khỏi hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")

            elif lua_chon == 4:
                uu_tien = tram.hang_uu_tien.to_list()
                thuong = tram.hang_thuong.to_list()

                print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")

            elif lua_chon == 5:
                bien_so = chuan_hoa_bien_so(input("Nhập biển số xe: "))
                lich.dat_lich(bien_so)

                print(f"Đã đặt lịch cho {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 6:
                bien_so = chuan_hoa_bien_so(input("Nhập biển số xe cần hủy lịch: "))

                if lich.huy_lich(bien_so):
                    print(f"Đã hủy lịch của {bien_so}.")
                else:
                    print(f"Không tìm thấy lịch của {bien_so}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 7:
                bs = lich.hoan_tac()

                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 8:
                bs = lich.lam_lai()

                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == 9:
                kwh = int(input("Nhập số kWh đã sạc: "))
                tien = tien_sac(kwh)

                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}")

            elif lua_chon == 10:
                ket_qua = do_goi_het([20000, 40000, 80000])

                print("BẢNG SO SÁNH HIỆU NĂNG HÀNG ĐỢI")
                print(f"{'Số phần tử':<15}{'List (ms)':<15}{'LinkedQueue (ms)':<20}{'Deque (ms)':<15}")

                for n, ms_list, ms_linked, ms_deque in ket_qua:
                    print(f"{n:<15}{ms_list:<15}{ms_linked:<20}{ms_deque:<15}")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except (ValueError, IndexError) as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi: {e}")

        print()


if __name__ == "__main__":
    main()
