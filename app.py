HOC_PHI = 20000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    if not ma_sv:
        return False
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"]:
                return False

            if ma_sv in item["ds_sv"]:
                return False

            item["ds_sv"].append(ma_sv)
            return True

    return False


def xem_lop():
    tong = 0
    print("DANH SÁCH LỚP KỸ NĂNG")

    for item in lop:
        so_sv = len(item["ds_sv"])

        print("Mã lớp:", item["ma"])
        print("Tên lớp:", item["ten"])
        print("Số sinh viên:", so_sv)
        print("Sĩ số:", item["si_so"])

        tong += so_sv * HOC_PHI

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if not ma_sv or not lop_cu or not lop_moi:
        return False

    if not isinstance(ma_sv, str):
        return False

    if lop_cu == lop_moi:
        return False

    cu = None
    moi = None

    for item in lop:
        if item["ma"] == lop_cu:
            cu = item
        if item["ma"] == lop_moi:
            moi = item

    if cu is None or moi is None:
        return False

    if ma_sv not in cu["ds_sv"]:
        return False

    if ma_sv in moi["ds_sv"]:
        return False

    if len(moi["ds_sv"]) >= moi["si_so"]:
        return False

    cu["ds_sv"].remove(ma_sv)
    moi["ds_sv"].append(ma_sv)

    return True