"""Bài N4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "N4")
k.bo_khung(tieu_de="Thời khóa biểu lớp CNTT1")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Thời khóa biểu lớp CNTT1")])
# "#": ô tiêu đề; "^": chỗ thuộc về ô ở hàng trên trải xuống; "<": chỗ thuộc về ô bên trái trải sang
k.bang("Thời khóa biểu",
       dau=[["#Buổi", "#Tiết", "#Thứ Hai", "#Thứ Tư", "#Thứ Sáu"]],
       than=[["#Sáng", "#Tiết 1 và 2", "Toán", "Tin học", "Toán"],
             ["^", "#Tiết 3 và 4", "Tiếng Anh", "Thể dục", "Tin học"],
             ["Nghỉ trưa", "<", "<", "<", "<"],
             ["#Chiều", "#Tiết 5 và 6", "Tự học ở thư viện", "<", "Sinh hoạt lớp"]])
k.ket_luan()
