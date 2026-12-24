"""Bài C4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C4")
k.bo_khung(tieu_de="Tiệm cắt tóc Tông Đơ Vàng")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Bảng giá")
k.hop_linh_hoat(".price-row", "Mỗi dòng giá là hộp linh hoạt: tên dịch vụ bên trái, giá bên phải, cùng tâm theo chiều dọc",
                mong={"justify-content": "space-between", "align-items": "center"}, con=(".service", ".price"), so_con=2)
k.nhom("Thanh liên hệ nhanh")
k.hop_linh_hoat(".contact-bar", "Thanh liên hệ là hộp linh hoạt, ba nút cách đều (mọi khoảng bằng nhau, kể cả hai mép)",
                mong={"justify-content": "space-evenly"}, con="li", so_con=3)
k.ket_luan()
