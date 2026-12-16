from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


def hien_ds(ds):
    return ", ".join(ds) if ds else "trống"


def doc_kwh(text):
    try:
        kwh = int(text)
        if not 1 <= kwh <= 200:
            raise ValueError
    except ValueError:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200") from None
    return kwh


def main():
    tram = TramSac()
    lich = LichSac()
    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm\n2. Gọi xe vào trụ sạc\n3. Xe rời hàng chờ\n4. Xem hàng chờ\n5. Đặt lịch sạc\n6. Huỷ lịch sạc\n7. Hoàn tác lịch\n8. Làm lại lịch\n9. Tính tiền sạc\n10. Đo hiệu năng\n0. Thoát")
    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        try:
            if chon == "0":
                print("Tạm biệt!")
                print()
                break
            elif chon == "1":
                loai, bien_so = tram.xe_den(input("Biển số: "), input("Phần trăm pin: "))
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bien_so} vào hàng {ten_hang}.")
            elif chon == "2":
                bien_so = tram.goi_xe()
                print(f"Mời xe {bien_so} vào trụ sạc." if bien_so is not None else "Không có xe đang chờ.")
            elif chon == "3":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_hang(bien_so):
                    print(f"Xe {bien_so} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif chon == "4":
                n_u, n_t = tram.so_xe_cho()
                print(f"Ưu tiên ({n_u}): {hien_ds(tram.uu_tien.to_list())}")
                print(f"Thường ({n_t}): {hien_ds(tram.thuong.to_list())}")
                print(f"Vừa gọi: {hien_ds(tram.gan_day)}")
            elif chon == "5":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
            elif chon == "6":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch của {bien_so}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
            elif chon == "7":
                bien_so = lich.hoan_tac()
                print(f"Đã hoàn tác thao tác của {bien_so}." if bien_so is not None else "Không có thao tác để hoàn tác.")
            elif chon == "8":
                bien_so = lich.lam_lai()
                print(f"Đã làm lại thao tác của {bien_so}." if bien_so is not None else "Không có thao tác để làm lại.")
            elif chon == "9":
                kwh = doc_kwh(input("Số kWh: "))
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}đ")
            elif chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, a, b, c in do_goi_het((20000, 40000, 80000)):
                    print(f"{n} | {a:.1f} | {b:.1f} | {c:.1f}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            if chon in ("5", "6", "7", "8"):
                print(f"Lịch sạc: {hien_ds(lich.ds_lich)}")
        except (ValueError, IndexError) as loi:
            print(f"Lỗi: {loi}")
        print()


if __name__ == "__main__":
    main()
