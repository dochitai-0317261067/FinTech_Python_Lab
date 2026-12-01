import math
import random
from datetime import datetime

# 1. Nhap thong tin dau vao
von_ban_dau = float(input("Nhap so von ban dau (trieu dong): "))
so_nam = int(input("Nhap so nam du kien nghi huu: "))

# Kiem tra du lieu
if not math.isfinite(von_ban_dau) or von_ban_dau <= 0 or so_nam <= 0:
    print("Du lieu khong hop le!")
else:

    # 2. Tinh ngay nghi huu
    ngay_hien_tai = datetime.now()

    try:
        ngay_nghi_huu = ngay_hien_tai.replace(
            year=ngay_hien_tai.year + so_nam
        )
    except ValueError:
        # Xu ly truong hop ngay 29/02
        ngay_nghi_huu = ngay_hien_tai.replace(
            year=ngay_hien_tai.year + so_nam,
            day=28
        )

    # 3. Mo phong Monte Carlo
    ket_qua = []

    for i in range(10):
        tai_san = von_ban_dau

        for nam in range(so_nam):
            lai_suat = random.uniform(-0.02, 0.12)

            tai_san = tai_san * (1 + lai_suat)

        ket_qua.append(tai_san)

    # 4. Tim tai san thap nhat va cao nhat
    tai_san_thap_nhat = min(ket_qua)
    tai_san_cao_nhat = max(ket_qua)

    # 5. In bao cao
    print("\n========== BAO CAO KE HOACH HUU TRI ==========")

    print("Ngay lap ke hoach:", ngay_hien_tai.strftime("%d/%m/%Y %H:%M:%S"))

    print("Ngay nghi huu:", ngay_nghi_huu.strftime("%d/%m/%Y"))

    print("So von ban dau:", format(von_ban_dau, ",.2f"), "trieu dong")

    print("So nam du kien:", so_nam, "nam")

    print("\n--- KET QUA 10 KICH BAN ---")

    for i in range(10):
        print(
            "Kich ban", i + 1, ":",
            format(ket_qua[i], ",.2f"),
            "trieu dong"
        )

    print("\nTai san thap nhat:",
          format(tai_san_thap_nhat, ",.2f"), "trieu dong")

    print("Tai san cao nhat:",
          format(tai_san_cao_nhat, ",.2f"), "trieu dong")

    print("==============================================")
