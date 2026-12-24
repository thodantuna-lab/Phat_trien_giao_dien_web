"""Bài N1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N1")
k.bo_khung(tieu_de="Trang trại hoa hướng dương Nắng Mai")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Thanh điều hướng")
k.hop_linh_hoat(".site-nav ul", "Danh sách điều hướng là hộp linh hoạt, có đúng bốn mục", con="li", so_con=4)
k.hop_huong_dong(".site-nav ul", "Liên kết nằm một hàng và tự xuống dòng khi hết chỗ (flex-wrap: wrap, hoặc flex-flow)", huong="row", dong="wrap")
k.kiem_gap_s09(".site-nav ul", "Khoảng cách: 0.5rem giữa hai dòng, 1.5rem giữa hai liên kết cùng dòng", hang="0.5rem", cot="1.5rem")
k.danh_sach_dat_lai(".site-nav ul", "Danh sách điều hướng bỏ vùng đệm trái và dấu đầu dòng")
k.nhom("Nhãn giống hoa")
k.hop_linh_hoat(".variety-list", "Danh sách giống hoa là hộp linh hoạt, có đúng tám nhãn", con="li", so_con=8)
k.hop_huong_dong(".variety-list", "Nhãn nằm một hàng và tự xuống dòng khi hết chỗ", huong="row", dong="wrap")
k.kiem_gap_s09(".variety-list", "Khoảng cách giữa các nhãn là 0.5rem, cả ngang lẫn dọc (gap)", hang="0.5rem", cot="0.5rem")
k.khong_le_giua_con(".variety-list", "Nhãn không còn lề phải, lề dưới (khoảng cách do gap của hộp cha)")
k.danh_sach_dat_lai(".variety-list", "Danh sách giống hoa bỏ vùng đệm trái và dấu đầu dòng")
k.ket_luan()
