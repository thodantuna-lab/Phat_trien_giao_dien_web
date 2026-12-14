"""Bài C2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "C2")
k.bo_khung(tieu_de="Nội quy phòng 204")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Nội quy phòng 204"), (2, "Đồ dùng chung"), (2, "Khi là người ra khỏi phòng cuối cùng")])
k.danh_sach("ul", ["Nồi cơm điện", "Ấm đun nước", "Quạt đứng"], "Ba món đồ dùng chung là danh sách không thứ tự")
k.danh_sach("ol", ["Tắt bếp và rút phích nồi cơm.", "Đóng cửa sổ.", "Khóa cửa, để chìa ở hộp số 204."],
            "Ba việc khi ra khỏi phòng là danh sách có thứ tự")
k.chu_rieng("Không cho người lạ mượn chìa khóa phòng.", "strong", "Câu cấm cho mượn chìa khóa được đánh dấu là nội dung quan trọng")
k.noi_dung("Không cho người lạ mượn chìa khóa phòng.", "p", "Câu cấm cho mượn chìa khóa nằm trong một đoạn văn")
k.it_nhat("hr", 1, "Có đường kẻ ngang tách phần ghi chú cuối trang")
k.noi_dung("Phòng họp vào tối Chủ nhật đầu tháng.", "p", "Dòng ghi chú cuối trang là một đoạn văn")
k.ket_luan()
