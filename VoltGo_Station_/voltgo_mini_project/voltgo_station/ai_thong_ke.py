def trang_thai_phien(phien):
    if isinstance(phien, dict):
        return phien["trang_thai"]
    if hasattr(phien, "trang_thai"):
        return phien.trang_thai
    if isinstance(phien, (list, tuple)):
        return phien[-1]
    raise ValueError("Phiên sạc không hợp lệ")


def bo_phien_xong(ds_phien):
    return [phien for phien in ds_phien if trang_thai_phien(phien) != "xong"]
