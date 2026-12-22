"""Bài N1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BonPhia, DungDonVi, Vien
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "N1")
k.bo_khung(tieu_de="Tiêm phòng thú cưng - Phòng khám Đuôi Ngắn")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07()
k.nhom("Trang không cuộn ngang")
k.border_box_dau_tep()
k.be_rong_co_dinh()
k.quy_tac("main", {"width": DungDonVi("90%"), "margin": BonPhia("0 auto")}, "Nội dung chính rộng 90% phần tử cha, nằm giữa")
k.quy_tac(".booking-box", {"width": DungDonVi("100%"), "padding": BonPhia("24px"), "border": Vien("2px solid #1b5e4a")},
          "Khung đặt lịch giữ nguyên: rộng 100%, đệm 24px, viền 2px")
k.nhom("Cỡ chữ theo cài đặt của người đọc")
k.co_chu_rem()
k.khong_quy_tac("html", "font-size", "Không đặt cỡ chữ cho thẻ html", "rem tính theo cỡ chữ của html; đặt cỡ cố định cho html thì chữ không lớn theo cài đặt.")
k.quy_tac("body", {"font-size": DungDonVi("1rem")}, "Thân trang: 16 px là 1rem")
k.quy_tac(".site-name", {"font-size": DungDonVi("1.375rem")}, "Tên phòng khám: 22 px là 1.375rem")
k.quy_tac("h1", {"font-size": DungDonVi("1.875rem")}, "Tiêu đề trang: 30 px là 1.875rem")
k.quy_tac("h2", {"font-size": DungDonVi("1.375rem")}, "Tiêu đề mục: 22 px là 1.375rem")
k.quy_tac("footer", {"font-size": DungDonVi("0.875rem")}, "Chân trang: 14 px là 0.875rem")
k.ket_luan()
