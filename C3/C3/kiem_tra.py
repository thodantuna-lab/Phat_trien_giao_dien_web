"""Bài C3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C3")
k.bo_khung(tieu_de="Gian hàng hạt giống Hạt Mầm")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Khung thông báo nghỉ bán")
k.hop_linh_hoat(".notice", "Khung thông báo là hộp linh hoạt cao 12rem, căn giữa theo cả hai trục",
                mong={"justify-content": "center", "align-items": "center", "height": "12rem"}, con=".notice-text", so_con=1)
k.khong_dat_thuoc_tinh(".notice", ["position", "top", "right", "bottom", "left"], "Không căn giữa bằng position",
                       "Căn giữa đã có justify-content và align-items của hộp cha.")
k.khong_dat_thuoc_tinh(".notice-text", ["position", "top", "right", "bottom", "left"], "Đoạn thông báo không tự định vị để căn giữa",
                       "Căn giữa đặt ở hộp cha, không đặt ở phần tử con.")
k.nhom("Ô cập nhật ở góc")
k.hop_linh_hoat(".corner-note", "Ô cập nhật là hộp linh hoạt cao 6rem, dồn dòng chữ về góc dưới bên phải",
                mong={"justify-content": "flex-end", "align-items": "flex-end", "height": "6rem"}, con=".stamp", so_con=1)
k.ket_luan()
