import re
from collections import deque
from ctdl import LinkedQueue


def chuan_hoa_bien_so(bien_so_text):
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bien_so = bien_so_text.strip().upper()
    if not re.fullmatch(r"[0-9]{2}[A-Z]-[0-9]{3}\.[0-9]{2}", bien_so):
        raise ValueError("Biển số không hợp lệ")
    return bien_so


class TramSac:
    def __init__(self):
        self.uu_tien = LinkedQueue()
        self.thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._dem_uu_tien = 0

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        try:
            if type(pin_text) not in (str, int):
                raise ValueError
            pin = int(pin_text)
            if not 0 <= pin <= 100:
                raise ValueError
        except ValueError:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100") from None
        if bien_so in self.uu_tien.to_list() or bien_so in self.thuong.to_list():
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < 20:
            self.uu_tien.enqueue(bien_so)
            return "uu_tien", bien_so
        self.thuong.enqueue(bien_so)
        return "thuong", bien_so

    def goi_xe(self):
        if not self.thuong.is_empty() and (self.uu_tien.is_empty() or self._dem_uu_tien >= 3):
            bien_so = self.thuong.dequeue()
            self._dem_uu_tien = 0
        elif not self.uu_tien.is_empty():
            bien_so = self.uu_tien.dequeue()
            self._dem_uu_tien = min(3, self._dem_uu_tien + 1)
        else:
            return None
        self.gan_day.append(bien_so)
        return bien_so

    def so_xe_cho(self):
        return self.uu_tien.size(), self.thuong.size()

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        return self.uu_tien.roi_hang(bien_so) or self.thuong.roi_hang(bien_so)
