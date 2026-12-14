"""Bài N3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "N3")
k.bo_khung(tieu_de="Câu lạc bộ cầu lông")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Câu lạc bộ cầu lông khoa Công nghệ"), (2, "Lịch tập tháng 10")])
# "^": chỗ thuộc về ô ở hàng trên trải xuống; "<": chỗ thuộc về ô bên trái trải sang; "?": ô gọi tên hàng, th hay td đều đúng
k.bang("Bảng lịch tập",
       dau=[["#Buổi", "#Giờ", "#Sân", "#Người phụ trách"]],
       than=[["?Thứ Ba", "18 giờ", "Sân số 2", "Minh"],
             ["?Thứ Năm", "19 giờ", "^", "Hà"],
             ["?Thứ Bảy", "7 giờ", "Sân số 1", "Minh"]],
       chan=[["Nghỉ tập khi nhà thi đấu có giải.", "<", "<", "<"]])
k.ket_luan()
