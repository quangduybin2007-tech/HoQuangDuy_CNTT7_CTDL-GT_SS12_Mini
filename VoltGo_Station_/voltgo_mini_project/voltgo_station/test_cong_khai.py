import subprocess
import sys
from pathlib import Path
from collections import deque
from tram_sac import TramSac, chuan_hoa_bien_so
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het
from ai_thong_ke import bo_phien_xong


def kiem_tra_value_error(ham, thong_bao):
    try:
        ham()
    except ValueError as loi:
        assert str(loi) == thong_bao
    else:
        assert False, "Thiếu ngoại lệ"


def test_chuan_hoa():
    assert chuan_hoa_bien_so(" 51k-123.45 ") == "51K-123.45"
    for ma in ("", "ABC", "51K12345", "51KK-123.45", "51K-123.4"):
        kiem_tra_value_error(lambda: chuan_hoa_bien_so(ma), "Biển số không hợp lệ")


def test_pin_va_trung():
    t = TramSac()
    assert t.xe_den("51k-001.00", "19") == ("uu_tien", "51K-001.00")
    assert t.xe_den("51K-002.00", "20") == ("thuong", "51K-002.00")
    for pin in ("", "abc", "-1", "101", "2.5", 3.5, True):
        kiem_tra_value_error(lambda: t.xe_den("51K-003.00", pin), "Pin phải là số nguyên từ 0 đến 100")
    kiem_tra_value_error(lambda: t.xe_den(" 51k-001.00 ", "50"), "Xe đã có trong hàng chờ")
    assert t.so_xe_cho() == (1, 1)


def test_goi_xe_va_gan_day():
    t = TramSac()
    ma = [f"51K-{i:03d}.00" for i in range(1, 8)]
    for i, bien in enumerate(ma):
        t.xe_den(bien, "19" if i < 5 else "20")
    thu_tu = [ma[i] for i in (0, 1, 2, 5, 3, 4, 6)]
    assert [t.goi_xe() for _ in ma] == thu_tu
    assert isinstance(t.gan_day, deque) and t.gan_day.maxlen == 5
    assert list(t.gan_day) == thu_tu[-5:]
    assert t.goi_xe() is None and t.so_xe_cho() == (0, 0)


def test_goi_khi_thuong_den_muon():
    t = TramSac()
    for i in range(4):
        t.xe_den(f"51K-{i:03d}.00", "0")
    for i in range(3):
        assert t.goi_xe() == f"51K-{i:03d}.00"
    t.xe_den("51K-009.00", "100")
    assert t.goi_xe() == "51K-009.00"
    assert t.goi_xe() == "51K-003.00"


def test_roi_hang():
    t = TramSac()
    t.xe_den("51K-001.00", 0)
    t.xe_den("51K-002.00", 100)
    assert t.roi_hang("51k-001.00") is True
    assert t.roi_hang("51K-001.00") is False
    assert t.roi_hang("51K-002.00") is True
    assert t.so_xe_cho() == (0, 0)


def test_tien_sac():
    for k, tien in ((0, 0), (1, 3500), (10, 35000), (11, 39000), (30, 115000), (31, 119500), (35, 137500), (200, 880000)):
        assert tien_sac(k) == tien
    assert tien_sac(8, [(3, 10), (2, 20), (None, 30)]) == 160
    assert dinh_dang_tien(137500) == "137.500"


def test_hieu_nang():
    rows = do_goi_het([10, 100, 1000])
    assert [row[0] for row in rows] == [10, 100, 1000]
    for row in rows:
        assert len(row) == 4
        assert all(type(x) is float and x >= 0 and round(x, 1) == x for x in row[1:])


def test_bo_phien_xong():
    data = [{"trang_thai": "xong"}, {"trang_thai": "cho"}, {"trang_thai": "xong"}, {"trang_thai": "dang_sac"}]
    copy = data[:]
    assert bo_phien_xong(data) == [data[1], data[3]]
    assert data == copy and bo_phien_xong(data) is not data
    assert bo_phien_xong([]) == []
    assert bo_phien_xong([("A", "xong"), ("B", "cho")]) == [("B", "cho")]


def test_cli():
    keys = [
        "4", "2", "x", "1", "bad", "20",
        "1", "51K-001.00", "abc", "1", "51k-001.00", "10",
        "1", "51K-002.00", "20", "1", "51K-001.00", "20", "4",
        "2", "3", "51K-002.00", "3", "51K-002.00",
        "5", "51K-123.45", "5", "51K-123.45", "6", "51K-123.45",
        "7", "8", "8", "9", "abc", "9", "0", "9", "35", "10", "0",
    ]
    process = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("main.py"))],
        input="\n".join(keys) + "\n", capture_output=True, encoding="utf-8",
        timeout=15
    )
    assert process.returncode == 0, process.stderr
    assert not process.stderr
    expected = [
        "Ưu tiên (0): trống", "Không có xe đang chờ.",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.",
        "Lỗi: Biển số không hợp lệ", "Lỗi: Pin phải là số nguyên từ 0 đến 100",
        "Đã xếp 51K-001.00 vào hàng ưu tiên.", "Đã xếp 51K-002.00 vào hàng thường.",
        "Lỗi: Xe đã có trong hàng chờ", "Ưu tiên (1): 51K-001.00",
        "Mời xe 51K-001.00 vào trụ sạc.", "Xe 51K-002.00 đã rời hàng chờ.",
        "Lỗi: Không tìm thấy xe trong hàng chờ", "Đã đặt lịch cho 51K-123.45.",
        "Lịch sạc: 51K-123.45", "Lỗi: Xe đã có lịch sạc",
        "Đã huỷ lịch của 51K-123.45.", "Lịch sạc: trống",
        "Đã hoàn tác thao tác của 51K-123.45.", "Lịch sạc: 51K-123.45",
        "Đã làm lại thao tác của 51K-123.45.", "Lịch sạc: trống",
        "Không có thao tác để làm lại.", "Lỗi: Số kWh phải là số nguyên từ 1 đến 200",
        "Lỗi: Số kWh phải là số nguyên từ 1 đến 200", "Tiền sạc 35 kWh: 137.500đ",
        "n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)", "Tạm biệt!",
    ]
    pos = 0
    for message in expected:
        index = process.stdout.find(message, pos)
        assert index >= 0, message
        pos = index + len(message)
