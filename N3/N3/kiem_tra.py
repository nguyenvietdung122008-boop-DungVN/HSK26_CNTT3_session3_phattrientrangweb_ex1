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
k.bo_khung(tieu_de="Câu lạc bộ cây ban công Lá Mới")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.head_dung_cho()
k.khong_div_thay_vung()
k.vung("header", "Phần đầu trang hiển thị: một header ngay trong body, chứa thanh điều hướng", chua=("nav",))
k.nav_co_lien_ket("Thanh điều hướng chứa đủ ba liên kết chính", so_it_nhat=3,
                  cac_lien_ket=[("Trang chủ", "index.html"), ("Đăng ký thành viên", "thanh-vien.html"), ("Lịch họp", "#lich-hop")])
k.lien_ket_trong_trang()
k.mot_main()
k.it_nhat("article", 1, "Bài hướng dẫn là một bài viết trọn ý nằm trong nội dung chính", trong="main")
k.it_nhat("section", 3, "Ba mục của bài là ba mục riêng nằm trong bài viết", trong="article")
k.section_co_tieu_de()
k.dan_y([(1, "Tưới cây ban công mùa nắng"), (2, "Tưới lúc nào"), (2, "Tưới bao nhiêu"),
         (2, "Dấu hiệu cây thiếu nước"), (2, "Đổi cây tháng này")])
k.danh_sach("ul", ["Chậu nhỏ: một cốc nước mỗi ngày.", "Chậu lớn: hai cốc nước, cách ngày.",
                   "Cây mọng nước: mỗi tuần một lần."], "Ba ý ngang hàng của mục \"Tưới bao nhiêu\"")
k.noi_dung("Mang một chậu cây con", "p", "Khung đổi cây là nội dung phụ, nằm ngoài bài viết", trong="aside")
k.vung("footer", "Chân trang: một footer ngay trong body")
k.noi_dung("Lịch họp: 19 giờ thứ Năm", "p", "Dòng lịch họp nằm trong chân trang", trong="footer")
k.thu_tu_vung(["header", "main", "footer"], "Thứ tự: đầu trang, nội dung chính, chân trang")
k.so_vung("Trang có đủ năm vùng: banner, navigation, main, complementary, contentinfo", dung=5,
          phai_co=("banner", "navigation", "main", "complementary", "contentinfo"))
k.ket_luan()
