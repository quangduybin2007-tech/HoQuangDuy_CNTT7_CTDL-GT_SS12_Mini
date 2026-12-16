BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    if type(kwh) is not int or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")

    def tinh(con_lai, vi_tri):
        if con_lai == 0:
            return 0
        muc, don_gia = bang_gia[vi_tri]
        if muc is None or con_lai <= muc:
            return con_lai * don_gia
        return muc * don_gia + tinh(con_lai - muc, vi_tri + 1)

    return tinh(kwh, 0)


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".")
