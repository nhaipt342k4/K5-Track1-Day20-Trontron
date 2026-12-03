"""Chặng 2 · Bước 5 · File nguồn dashboard dạng .xlsx.

Gom các bảng ĐÃ TỔNG HỢP trong work/dashboard/data/ thành work/dashboard/dashboard.xlsx,
mỗi phần A / B / C một sheet, kèm biểu đồ Excel. Không có data gốc, không có chữ người học.
Chạy sau 04_metrics.py và 06_segments.py:  python work/scripts/08_dashboard_xlsx.py
"""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "work" / "dashboard" / "data"
OUT = ROOT / "work" / "dashboard" / "dashboard.xlsx"
HEAD = PatternFill("solid", fgColor="DCE9F9")

KPI = [
    ("Activation 7 ngày", "30,0% (160)", "Xem hết ≥ 1 video (phủ ≥ 90%, gộp đoạn trùng) trong 7 ngày kể từ ngày có dấu vết đầu tiên",
     "533 người hoạt động có ngày đầu ≤ 23/11", "Outcome"),
    ("North Star · buổi học chủ động", "8,2% tuần 23/11 (11,7% · 18,7% hai tuần trước)",
     "Trong tuần, cùng một ngày học: xem hết ≥ 1 video VÀ tự tạo ý (tin tự viết cho AI hoặc viết sổ)",
     "Người có ≥ 1 ngày hoạt động trong tuần (245 tuần 23/11)", "Outcome"),
    ("Retention tuần 1 · cohort 09/11", "43,5% (đếm phiên: 25,3%)", "Có ≥ 1 ngày hoạt động ở tuần kế tiếp tuần đầu tiên",
     "352 người có dấu vết đầu tiên trong tuần 09/11", "Outcome"),
    ("Xem hết video", "41,2%", "Cặp người × video có phần đã phát (gộp đoạn trùng) phủ ≥ 90%",
     "4.931 cặp người × video đã mở", "Output"),
    ("Tự viết cho trợ giảng AI", "28,6% (tính cả bấm nút: 34,9%)",
     "Có ≥ 1 tin tự viết; không tính tin bấm nút hay tin chép nguyên câu gợi ý slide",
     "588 người hoạt động 07/10–30/11", "Output"),
    ("Sổ hiểu bài · viết ≥ 1 ý", "8,1% (mở sổ 36,7%)", "Viết ≥ 1 ý trong sổ (file 07)",
     "308 người hoạt động từ 17/11, lớp AI20K Level 3-4", "Output"),
]
GUARD = [
    ("Hỏi lại cùng câu", "11,9%"),
    ("'Xem hết' giả nhờ tua tới cuối", "4,9% cặp có video_ended"),
    ("Độ trễ AI", "p50 2,4 giây · p90 4,7 giây"),
]


def put(ws, df, r0=1, c0=1):
    for j, col in enumerate(df.columns):
        cell = ws.cell(r0, c0 + j, col)
        cell.font, cell.fill = Font(bold=True), HEAD
    for i, row in enumerate(df.itertuples(index=False), start=1):
        for j, v in enumerate(row):
            ws.cell(r0 + i, c0 + j, v)
    for j, col in enumerate(df.columns):
        w = max([len(str(col))] + [len(str(v)) for v in df.iloc[:, j]])
        ws.column_dimensions[get_column_letter(c0 + j)].width = min(max(w + 2, 10), 60)
    return r0 + len(df)


def chart(kind, title, ws, x_col, y_cols, last_row, anchor, y_title, x_title):
    ch = LineChart() if kind == "line" else BarChart()
    ch.title, ch.y_axis.title, ch.x_axis.title = title, y_title, x_title
    ch.height, ch.width = 8, 16
    for c in y_cols:
        ch.add_data(Reference(ws, min_col=c, min_row=1, max_row=last_row), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=x_col, min_row=2, max_row=last_row))
    ws.add_chart(ch, anchor)


wb = Workbook()

# Đọc
ws = wb.active
ws.title = "Doc"
lines = [
    "Dashboard Preclass · file nguồn của dashboard.png",
    "Chỉ chứa bảng đã tổng hợp (số theo tuần, ngày, mốc, nhóm). Không có data gốc, không có chữ người học.",
    "Đã lọc tài khoản dev, labcoach-k3, (không ghi) (ngã rẽ N1). Định nghĩa chi tiết: work/2-metrics-dashboard.md.",
    "A_TongQuan: 6 thẻ KPI + chỉ số canh chừng.",
    "B1_Video, B2_TroGiangAI, B3_SoHieuBai: ba tính năng.  C_PhanNhom: ba nhóm người dùng (Chặng 4).",
    "NorthStar_Tuan: North Star theo tuần.  Sinh bởi work/scripts/08_dashboard_xlsx.py.",
]
for i, t in enumerate(lines, 1):
    ws.cell(i, 1, t).font = Font(bold=(i == 1), size=13 if i == 1 else 11)
ws.column_dimensions["A"].width = 110

# A
ws = wb.create_sheet("A_TongQuan")
r = put(ws, pd.DataFrame(KPI, columns=["Thẻ", "Con số", "Định nghĩa", "Mẫu số", "Output hay outcome"]))
ws.cell(r + 2, 1, "Chỉ số canh chừng").font = Font(bold=True)
put(ws, pd.DataFrame(GUARD, columns=["Chỉ số", "Giá trị"]), r0=r + 3)
for row in ws.iter_rows():
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical="top")

# North Star theo tuần
ns = pd.read_csv(D / "north_star_weekly.csv", encoding="utf-8-sig").rename(columns={
    "wk": "tuan_bat_dau", "nguoi_hoat_dong_tuan": "nguoi_hoat_dong", "nguoi_co_buoi_hoc_chu_dong": "nguoi_co_buoi_hoc_chu_dong",
    "pct": "pct_north_star"})
ws = wb.create_sheet("NorthStar_Tuan")
last = put(ws, ns)
chart("bar", "North Star · % người có buổi học chủ động trong tuần", ws, 1, [4], last, "F2", "%", "Tuần")

# B1 Video
v = pd.read_csv(D / "video_dropoff.csv", encoding="utf-8-sig")
ws = wb.create_sheet("B1_Video")
last = put(ws, v)
ws.cell(1, 4, "Trên 2.935 cặp đã phát ≥ 1 giây. Ngoài ra 1.996/4.931 cặp (40%) mở mà không phát giây nào.")
chart("line", "Video · % cặp còn xem tới mốc x% độ dài", ws, 1, [2], last, "D3", "% cặp", "Mốc (% độ dài video)")

# B2 Trợ giảng AI: gộp vị trí từng tin thành bảng đếm theo đoạn 10% video
q = pd.read_csv(D / "ai_question_positions.csv", encoding="utf-8-sig")
q["doan_video"] = (q["pct"].clip(0, 99.999) // 10 * 10).astype(int)
pos = (q.assign(loai=q["bam_nut"].map({True: "tin_bam_nut", False: "tin_tu_viet"}))
         .pivot_table(index="doan_video", columns="loai", values="pct", aggfunc="size", fill_value=0)
         .reset_index())
pos["doan_video"] = pos["doan_video"].map(lambda x: f"{x}-{x + 10}%")
day = (q.pivot_table(index="ngay_hoc", columns=q["bam_nut"].map({True: "tin_bam_nut", False: "tin_tu_viet"}),
                     values="pct", aggfunc="size", fill_value=0).reset_index())
day.columns.name = None
ws = wb.create_sheet("B2_TroGiangAI")
last = put(ws, pos)
chart("bar", "Trợ giảng AI · tin hỏi theo vị trí trong video", ws, 1, [2, 3], last, "E2", "Số tin", "Đoạn video")
ws.cell(last + 3, 1, f"Theo ngày học ({len(q)} tin nối được với video)").font = Font(bold=True)
put(ws, day, r0=last + 4)

# B3 Sổ hiểu bài
nb = pd.read_csv(D / "notebook_daily.csv", encoding="utf-8-sig").rename(columns={"d": "ngay"})
ws = wb.create_sheet("B3_SoHieuBai")
last = put(ws, nb)
chart("line", "Sổ hiểu bài · số người theo ngày (từ 17/11)", ws, 1, [2, 3, 4], last, "F2", "Số người", "Ngày")

# C Phân nhóm
sg = pd.read_csv(D / "segments_summary.csv", encoding="utf-8-sig")
ws = wb.create_sheet("C_PhanNhom")
last = put(ws, sg)
cols = [list(sg.columns).index(c) + 1 for c in ["pct_xem_het_ge1", "pct_dung_AI_bat_ky", "pct_mo_so"]]
chart("bar", "Ba nhóm · % dùng từng tính năng", ws, 1, cols, last, "A7", "% người trong nhóm", "Nhóm")

wb.save(OUT)
print("Đã ghi", OUT.relative_to(ROOT))
