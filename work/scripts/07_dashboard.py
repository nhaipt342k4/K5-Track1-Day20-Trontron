"""Chặng 2 · Bước 5 + Chặng 4 · Dựng dashboard (ảnh PNG) từ bảng đã tổng hợp.

Chạy sau 01–06:  python work/scripts/07_dashboard.py
Đọc: work/clean/metrics.json, work/dashboard/data/*.csv (chỉ số tổng hợp, không có chữ người học)
Ghi: work/dashboard/dashboard.png
"""
from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
CLEAN, DASH = ROOT / "work" / "clean", ROOT / "work" / "dashboard"
M = json.loads((CLEAN / "metrics.json").read_text(encoding="utf-8"))
drop = pd.read_csv(DASH / "data" / "video_dropoff.csv", encoding="utf-8-sig")
aiq = pd.read_csv(DASH / "data" / "ai_question_positions.csv", encoding="utf-8-sig")
nbd = pd.read_csv(DASH / "data" / "notebook_daily.csv", encoding="utf-8-sig", index_col=0)
seg = pd.read_csv(DASH / "data" / "segments_summary.csv", encoding="utf-8-sig", index_col=0)

# vai trò màu (reference palette, light mode)
S1, S2, S3 = "#257de0", "#f47230", "#00b894"
TXT, TXT2, GRID, SURF, CARD = "#191919", "#666666", "#e6e6e6", "#ffffff", "#f6f7f9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
                     "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
                     "axes.spines.top": False, "axes.spines.right": False})
vn = lambda x, d=1: f"{x:,.{d}f}".replace(",", " ").replace(".", ",").replace(" ", ".")

fig = plt.figure(figsize=(17, 23), facecolor=SURF)
fig.text(0.03, 0.985, "Preclass · Người học có đang hiểu bài trước buổi lớp không?", fontsize=20, weight="bold", color=TXT, va="top")
fig.text(0.03, 0.968, "Data 07/10–30/11/2026 · đã lọc tài khoản dev, labcoach, (không ghi) · 588 người hoạt động · "
         "nguồn: work/scripts/01–07", fontsize=10.5, color=TXT2, va="top")


def section(y, title, sub):
    fig.text(0.03, y, title, fontsize=15, weight="bold", color=TXT, va="top")
    fig.text(0.03, y - 0.014, sub, fontsize=10, color=TXT2, va="top")


# ------------------------------------------------------------------ A. Tổng quan
section(0.948, "A. Tổng quan", "6 thẻ KPI · mỗi thẻ: con số, định nghĩa, mẫu số, so với gì")
ns = M["north_star_tuan"]
r = M["retention_cohort_0911"]
cards = [
    ("Activation 7 ngày", f"{vn(M['activation_pct'])}%", "OUTCOME",
     "Xem hết ≥1 video (phủ ≥90%) trong 7 ngày\nkể từ ngày có dấu vết đầu tiên",
     f"Mẫu số: {M['activation_mau']} người (ngày đầu ≤ 23/11)",
     f"So với: 'mở video' trong 7 ngày = {vn(M['activation_mo_video_pct'])}%"),
    ("North Star · buổi học chủ động", f"{vn(ns['23/11']['pct'])}%", "OUTCOME",
     "Người vừa xem hết video ngày N, vừa tự tạo ý\nvề ngày N (tin tự viết / viết sổ) trong tuần",
     f"Mẫu số: {ns['23/11']['nguoi_hoat_dong_tuan']} người hoạt động tuần 23/11",
     f"So với: tuần 09/11 {vn(ns['09/11']['pct'])}% · tuần 16/11 {vn(ns['16/11']['pct'])}%"),
    ("Retention tuần 1 · cohort 09/11", f"{vn(r['tuan1'])}%", "OUTCOME",
     "Có ≥1 ngày hoạt động ở tuần kế tiếp tuần đầu\n(đếm ngày, không đếm phiên)",
     f"Mẫu số: {r['n']} người bắt đầu tuần 09/11",
     f"So với: tuần 2 = {vn(r['tuan2'])}% · nếu đếm phiên: 25,3%"),
    ("Xem hết video", "41,2%", "OUTPUT",
     "Cặp người × video có đoạn đã phát (gộp trùng)\nphủ ≥90% độ dài video",
     "Mẫu số: 4.931 cặp người × video đã mở",
     "So với: chỉ cặp đã phát ≥1 giây = 69,2%"),
    ("Tự viết cho trợ giảng AI", f"{vn(M['ai_pct_tu_viet_tren_A'])}%", "OUTPUT",
     "Có ≥1 tin tự viết; KHÔNG tính tin bấm nút\nhay chép nguyên câu gợi ý slide",
     f"Mẫu số: {M['nguoi_hoat_dong_A']} người hoạt động (07/10–30/11)",
     f"So với: tính cả bấm nút = {vn(M['ai_pct_bat_ky_tren_A'])}% · {vn(M['chat_pct_bam_nut'])}% tin là bấm nút"),
    ("Sổ hiểu bài · viết ≥1 ý", f"{vn(M['so_pct_viet'])}%", "OUTPUT",
     f"Viết ≥1 ý trong sổ · {vn(M['so_pct_viet_lai_tren_viet'],0)}% người viết\nđã viết lại sau nhận xét (outcome)",
     f"Mẫu số: {M['so_mau_so']} người hoạt động từ 17/11, lớp AI20K L3-4",
     f"So với: mở sổ = {vn(100*M['so_mo']/M['so_mau_so'])}% · chia tổng tài khoản = 1,2%"),
]
for i, (t, num, kind, d1, d2, d3) in enumerate(cards):
    col, row = i % 3, i // 3
    x0, y0, w, h = 0.03 + col * 0.318, 0.80 - row * 0.118, 0.300, 0.105
    fig.patches.append(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=0.006",
                                      transform=fig.transFigure, fc=CARD, ec=GRID, lw=1))
    fig.text(x0 + 0.012, y0 + h - 0.012, t, fontsize=11.5, weight="bold", color=TXT, va="top")
    fig.text(x0 + w - 0.012, y0 + h - 0.012, kind, fontsize=8.5, weight="bold",
             color=S1 if kind == "OUTCOME" else TXT2, va="top", ha="right")
    fig.text(x0 + 0.012, y0 + h - 0.030, num, fontsize=27, weight="bold", color=TXT, va="top")
    fig.text(x0 + 0.115, y0 + h - 0.032, d1, fontsize=8.8, color=TXT, va="top", linespacing=1.3)
    fig.text(x0 + 0.012, y0 + 0.024, d2, fontsize=8.8, color=TXT2, va="bottom")
    fig.text(x0 + 0.012, y0 + 0.008, d3, fontsize=8.8, color=TXT2, va="bottom")
fig.text(0.03, 0.672, f"Chỉ số canh chừng: hỏi lại cùng câu {vn(M['hoi_lai_cung_cau_pct'])}% (mẫu {M['hoi_lai_cung_cau_mau']} tin đang làm bài) · "
         f"'xem hết' giả nhờ tua tới cuối {M['ended_nhung_phu_duoi_90']}/{M['ended_tong']} = {vn(100*M['ended_nhung_phu_duoi_90']/M['ended_tong'])}% cặp có video_ended · "
         f"độ trễ AI p50 {vn(M['do_tre_p50_s'])}s, p90 {vn(M['do_tre_p90_s'])}s", fontsize=9.5, color=TXT2)

# ------------------------------------------------------------------ B. Theo tính năng
section(0.650, "B. Theo tính năng", "Mỗi biểu đồ trả lời một câu hỏi của PM tính năng")
axB1 = fig.add_axes([0.05, 0.415, 0.27, 0.19])
axB2 = fig.add_axes([0.385, 0.415, 0.27, 0.19])
axB3 = fig.add_axes([0.715, 0.415, 0.26, 0.19])

# B1 video drop-off
axB1.plot(drop["moc_pct"], drop["pct_cap_con_xem"], color=S1, lw=2)
axB1.fill_between(drop["moc_pct"], drop["pct_cap_con_xem"], color=S1, alpha=0.08)
axB1.set_ylim(0, 100); axB1.set_xlim(0, 100)
axB1.grid(axis="y", color=GRID, lw=0.8); axB1.set_axisbelow(True)
axB1.set_xlabel("Mốc trong video (% độ dài)"); axB1.set_ylabel("% cặp người × video đã phát mốc này")
for x in (0, 20, 100):
    yv = float(drop.loc[drop["moc_pct"] == x, "pct_cap_con_xem"].iloc[0])
    axB1.plot(x, yv, "o", color=S1, ms=6, mec=SURF, mew=2, clip_on=False)
    axB1.annotate(f"{vn(yv)}%", (x, yv), xytext=(4 if x < 100 else -4, 8), textcoords="offset points",
                  ha="left" if x < 100 else "right", fontsize=9, color=TXT)
axB1.set_title("Video · người học bỏ dở ở đâu?", loc="left", fontsize=11.5, weight="bold", color=TXT)
axB1.text(0, -0.17, f"Mẫu số: {M['dropoff_mau_cap']:,} cặp đã phát ≥1 giây (bỏ 1.996 cặp mở mà không phát).\n"
          "Rơi mạnh nhất ở 20% đầu (−12 điểm), rồi đi ngang; đoạn cuối rơi thêm ~5 điểm.".replace(",", "."),
          transform=axB1.transAxes, fontsize=8.8, color=TXT2, va="top")

# B2 vị trí hỏi AI
own = aiq[~aiq["bam_nut"]]
btn = aiq[aiq["bam_nut"]]
axB2.scatter(btn["pct"], btn["ngay_hoc"], s=14, color=S2, alpha=0.55, lw=0, label=f"Bấm nút / chép gợi ý ({len(btn)})")
axB2.scatter(own["pct"], own["ngay_hoc"], s=14, color=S1, alpha=0.55, lw=0, label=f"Tự viết ({len(own)})")
axB2.set_xlim(-2, 102); axB2.invert_yaxis()
axB2.set_xlabel("Vị trí trong video khi hỏi (% độ dài)"); axB2.set_ylabel("Ngày học")
axB2.grid(color=GRID, lw=0.6); axB2.set_axisbelow(True)
axB2.legend(loc="lower right", fontsize=8.5, frameon=True, framealpha=0.9, edgecolor=GRID)
axB2.set_title("Trợ giảng AI · hỏi lúc nào, ở đoạn nào?", loc="left", fontsize=11.5, weight="bold", color=TXT)
p = M["H3_tin_tu_viet_theo_phan_nam_pct"]
axB2.text(0, -0.17, f"Mỗi chấm = 1 tin ({M['H3_tin_dinh_vi_duoc']} tin nối được video, từ 07/10). Tin tự viết dồn ở\n"
          f"20% đầu ({vn(p[0])}%) và 20% cuối ({vn(p[4])}%) video; ngày học 1 nhiều tin nhất.",
          transform=axB2.transAxes, fontsize=8.8, color=TXT2, va="top")

# B3 Sổ hiểu bài theo ngày
x = range(len(nbd))
for col, c, lab, dy in [("mo_so", S1, "Mở sổ", 0), ("duoc_nhan_xet", S2, "Được nhận xét", 7), ("viet_lai_sau_nhan_xet", S3, "Viết lại", -7)]:
    axB3.plot(list(x), nbd[col], color=c, lw=2, marker="o", ms=4, mec=SURF, mew=1)
    axB3.annotate(lab, (len(nbd) - 1, nbd[col].iloc[-1]), xytext=(5, dy), textcoords="offset points", fontsize=8.5, color=TXT, va="center")
axB3.set_xticks(list(x)[::2]); axB3.set_xticklabels(nbd.index[::2], rotation=0, fontsize=8.5)
axB3.set_ylabel("Số người / ngày"); axB3.grid(axis="y", color=GRID, lw=0.8); axB3.set_axisbelow(True)
axB3.set_xlim(-0.5, len(nbd) + 2.5)
pk = int(nbd["mo_so"].values.argmax()); axB3.annotate(f"{nbd.index[pk]}: {nbd['mo_so'].iloc[pk]} người mở", (pk, nbd["mo_so"].iloc[pk]), xytext=(-8, 0), textcoords="offset points", ha="right", fontsize=8.5, color=TXT)
axB3.set_title("Sổ hiểu bài · từ 17/11 ai dùng, dùng tới đâu?", loc="left", fontsize=11.5, weight="bold", color=TXT)
axB3.text(0, -0.17, f"Phễu (mẫu số {M['so_mau_so']} người L3-4 hoạt động từ 17/11): mở {M['so_mo']} → viết {M['so_viet']}\n"
          f"→ viết lại sau nhận xét {M['so_viet_lai']}. Chỗ rơi lớn nhất: mở mà không viết (88/113).",
          transform=axB3.transAxes, fontsize=8.8, color=TXT2, va="top")

# ------------------------------------------------------------------ C. Phân nhóm
section(0.335, "C. Phân nhóm người dùng", "Nhóm chia theo số ngày hoạt động × mức chủ động với AI / Sổ hiểu bài. Video KHÔNG dùng để chia nhóm.")
axC = fig.add_axes([0.05, 0.085, 0.55, 0.20])
names = {"1 Ghé qua": "Ghé qua", "2 Học đều": "Học đều", "3 Học chủ động (pro)": "Học chủ động (pro)"}
metrics = [("pct_xem_het_ge1", "Xem hết ≥1 video"), ("pct_dung_AI_bat_ky", "Dùng trợ giảng AI\n(kể cả bấm nút)"), ("pct_mo_so", "Mở Sổ hiểu bài")]
colors = [S1, S2, S3]
w = 0.26
for j, (key, label) in enumerate(names.items()):
    vals = [seg.loc[key, m] for m, _ in metrics]
    xs = [i + (j - 1) * (w + 0.02) for i in range(len(metrics))]
    bars = axC.bar(xs, vals, width=w, color=colors[j], label=f"{label} · {int(seg.loc[key,'so_nguoi'])} người ({vn(seg.loc[key,'pct_tren_hoat_dong'])}%)")
    for xx, vv in zip(xs, vals):
        axC.text(xx, vv + 1.5, f"{vn(vv,0)}%", ha="center", fontsize=8.8, color=TXT)
axC.set_xticks(range(len(metrics))); axC.set_xticklabels([l for _, l in metrics], fontsize=9.5)
axC.set_ylim(0, 110); axC.set_ylabel("% người trong nhóm"); axC.grid(axis="y", color=GRID, lw=0.8); axC.set_axisbelow(True)
axC.legend(loc="upper center", bbox_to_anchor=(0.5, 1.14), ncol=3, fontsize=8.8, frameon=False)

tx = 0.64
fig.text(tx, 0.29, "Khác nhau thế nào", fontsize=11.5, weight="bold", color=TXT, va="top")
rows = [
    ("Ghé qua (51%)", "≤2 ngày. 34% tin nhắn là chào hỏi / ngoài bài: thử app rồi bỏ."),
    ("Học đều (35%)", "Xem video khá đều (48% xem hết ≥1) nhưng 83% tin hỏi AI\nlà bấm nút; 0% tin sâu; gần như không đáp bạn học AI."),
    ("Pro (14%)", "Xem hết trung vị 6 video; 34/40 người từng trả lời bạn\nhọc AI thuộc nhóm này. 18% tin sâu (hoi_sau + neu_y_rieng)."),
    ("4 pro đọc kỹ", "Tin trả lời bạn học AI sâu 45% (19/42) vs tự hỏi 13% (17/132).\nCó người 'chỉ nhắn nhiều': 49 tin, 6% sâu, 422/506 dấu vết\nvideo là chuyển tab (HV2F457E)."),
]
yy = 0.27
for h, b in rows:
    fig.text(tx, yy, h, fontsize=9.5, weight="bold", color=TXT, va="top")
    fig.text(tx + 0.095, yy, b, fontsize=9.2, color=TXT2, va="top", linespacing=1.3)
    yy -= 0.012 + 0.0115 * (b.count("\n") + 1)
fig.text(0.03, 0.035, "% sâu tính trên mẫu 300 tin gắn nhãn bằng Claude Opus 5.5 (prompt v1) và toàn bộ 174 tin của 4 pro user; "
         "độ khớp với nhãn tay: xem work/3-labeling/agreement.md.", fontsize=8.8, color=TXT2)

out = DASH / "dashboard.png"
fig.savefig(out, dpi=110, facecolor=SURF)
print("saved", out)
