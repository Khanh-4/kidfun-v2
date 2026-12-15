"""Nội dung báo cáo cuối kì (dữ liệu thuần, bao_cao_cuoi_ki.py dựng thành Word/PDF).

Mỗi khối là một tuple:
  ("h1", tiêu đề chương)        ("h2", tiêu đề mục)        ("h3", tiêu đề nhỏ, không đánh số)
  ("p", đoạn văn)               ("note", đoạn in nghiêng)  ("bullets", [dòng, ...])
  ("eq", công thức một dòng)    ("code", khối chữ đơn cách)
  ("table", chú thích, [tiêu đề cột], [[ô, ...], ...])
  ("fig", tên file trong hinh_cuoi_ki/ hoặc hinh_giua_ki/, hoặc đường dẫn tương đối repo, chú thích, rộng cm)
Số liệu lấy từ docs/thesis/01–12 và ml/reports/ (bản ngày 15/12/2026). Báo cáo không chứa tên trẻ, mã hồ sơ
hay tiêu đề video thật.
"""
from .chuong1 import CHUONG_1
from .chuong2 import CHUONG_2
from .chuong3 import CHUONG_3
from .chuong4 import CHUONG_4
from .chuong5 import CHUONG_5
from .chuong6 import CHUONG_6
from .chuong7 import CHUONG_7
from .ket_luan import KET_LUAN
from .mo_dau import LOI_CAM_ON, MO_DAU, TU_VIET_TAT
from .phu_luc import PHU_LUC
from .tai_lieu import TAI_LIEU

NGAY_BAO_CAO = "15/12/2026"

CHUONG = [MO_DAU, CHUONG_1, CHUONG_2, CHUONG_3, CHUONG_4, CHUONG_5, CHUONG_6, CHUONG_7, KET_LUAN]

__all__ = ["CHUONG", "LOI_CAM_ON", "NGAY_BAO_CAO", "PHU_LUC", "TAI_LIEU", "TU_VIET_TAT"]
