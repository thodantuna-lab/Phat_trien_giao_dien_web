"""Bài N1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "N1")
k.bo_khung(tieu_de="Dã ngoại lớp CNTT1")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Dã ngoại Đồi Thông Reo"), (2, "Lịch trình"), (2, "Chuẩn bị"), (3, "Đồ cá nhân"),
         (3, "Đồ dùng chung của tổ"), (2, "Chi phí")])
k.danh_sach("ol", ["6 giờ 30: tập trung ở cổng ký túc xá.", "7 giờ: xe xuất phát.", "16 giờ: lên xe về."],
            "Ba mốc của lịch trình là danh sách có thứ tự")
k.danh_sach("ul", ["Mũ và áo khoác mỏng", "Bình nước", "Giày đế bám"], "Đồ cá nhân là danh sách không thứ tự")
k.danh_sach("ul", ["Bạt trải", "Bếp nướng"], "Đồ dùng chung của tổ là danh sách không thứ tự")
k.chu_rieng("hết thứ Sáu, ngày 2 tháng 10", "strong", "Hạn đóng tiền được đánh dấu là nội dung quan trọng (chỉ cụm ghi hạn)",
            chap_nhan=("thứ Sáu, ngày 2 tháng 10", "ngày 2 tháng 10"))
k.noi_dung("Lớp đi dã ngoại vào Chủ nhật, ngày 11 tháng 10.", "p", "Câu mở đầu nằm trong một đoạn văn")
k.noi_dung("Mỗi bạn đóng 120.000 đồng cho lớp phó.", "p", "Câu về chi phí nằm trong một đoạn văn")
k.noi_dung("Đi đông đủ, về đúng giờ, không để lại rác.", "blockquote", "Lời nhắn của lớp trưởng được đánh dấu là trích dẫn")
k.ket_luan()
