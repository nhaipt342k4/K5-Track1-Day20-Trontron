"""Chặng 4 · Bước 1 · Phân nhóm người dùng theo số đếm hành vi, so ba tính năng giữa các nhóm.

Chạy sau 01–04:  python work/scripts/06_segments.py
Đầu ra: work/clean/segments.csv (ma_hv, nhóm, các số đếm), work/dashboard/data/segments_summary.csv
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA, CLEAN, DASH = ROOT / "data", ROOT / "work" / "clean", ROOT / "work" / "dashboard" / "data"
START = pd.Timestamp("2026-10-07")
BTN = ("giải thích giúp mình đoạn này trong bài giảng:", "Vì sao mình chọn sai câu này?")
pd.set_option("display.width", 220)


def read(n):
    return pd.read_csv(DATA / f"{n}.csv", encoding="utf-8-sig")


flag = pd.read_csv(CLEAN / "learners_flagged.csv", encoding="utf-8-sig")
grp = flag[flag["giu"] == 1].set_index("ma_hv")["nhom_lop"]
act = pd.read_csv(CLEAN / "active_learners.csv", encoding="utf-8-sig")
A = sorted(act.loc[act["hoat_dong_A_0710"] == 1, "ma_hv"])
ld = pd.read_csv(CLEAN / "learner_days.csv", encoding="utf-8-sig", parse_dates=["d"])
pc = pd.read_csv(CLEAN / "pair_completion.csv", encoding="utf-8-sig")
chat, nbe, nbv = read("05_tutor_chat"), read("07_notebook_entries"), read("08_notebook_events")
chat["t"] = pd.to_datetime(chat["thoi_diem_vn"])

txt = chat["cau_hoc_vien_viet"].fillna("")
norm = lambda s: s.strip().strip('"“”').strip().lower()
quoted = {norm(t[len(BTN[0]):]) for t in txt if t.startswith(BTN[0])}
chat["bam_nut"] = txt.str.startswith(BTN) | pd.Series([norm(t) in quoted for t in txt], index=chat.index)
c = chat[(chat["t"] >= START)]

S = pd.DataFrame(index=pd.Index(A, name="ma_hv"))
S["nhom_lop"] = [grp[h] for h in A]
S["so_ngay"] = ld.groupby("ma_hv").size()
S["so_tuan"] = ld.assign(w=ld["d"].dt.to_period("W-SUN")).groupby("ma_hv")["w"].nunique()
S["tin_tu_viet"] = c[~c["bam_nut"] & (c["kieu"] != "reply")].groupby("ma_hv").size()
S["tra_loi_ban_hoc_AI"] = c[~c["bam_nut"] & (c["kieu"] == "reply")].groupby("ma_hv").size()
S["tin_bam_nut"] = c[c["bam_nut"]].groupby("ma_hv").size()
S["video_mo"] = pc.groupby("ma_hv").size()
S["video_xem_het"] = pc[pc["phu_pct"] >= 90].groupby("ma_hv").size()
S["mo_so"] = nbv[nbv["su_kien"] == "so_hieu_bai_opened"].groupby("ma_hv").size()
S["y_viet"] = nbe.groupby("ma_hv").size()
S = S.fillna(0)
for col in S.columns[1:]:
    S[col] = S[col].astype(int)
S["chu_dong_AI"] = S["tin_tu_viet"] + S["tra_loi_ban_hoc_AI"]

# ---- định nghĩa nhóm (2 trục: độ đều đặn × mức chủ động; KHÔNG dùng số video xem hết để chia)
def seg(r):
    if r["so_ngay"] <= 2:
        return "1 Ghé qua"
    if r["chu_dong_AI"] >= 3 or r["y_viet"] >= 1:
        return "3 Học chủ động (pro)"
    return "2 Học đều"
S["nhom"] = S.apply(seg, axis=1)
S.to_csv(CLEAN / "segments.csv", encoding="utf-8-sig")

g = S.groupby("nhom")
summ = pd.DataFrame({
    "so_nguoi": g.size(),
    "pct_tren_hoat_dong": (100 * g.size() / len(S)).round(1),
    # trục chia nhóm (chỉ để mô tả, không để kết luận)
    "ngay_hd_trung_vi": g["so_ngay"].median(),
    "chu_dong_AI_trung_vi": g["chu_dong_AI"].median(),
    # so sánh ba tính năng (video không dùng để chia nhóm)
    "video_xem_het_trung_vi": g["video_xem_het"].median(),
    "pct_xem_het_ge1": (100 * g["video_xem_het"].apply(lambda x: (x >= 1).mean())).round(1),
    "ty_le_xem_het_tren_video_mo": (100 * g["video_xem_het"].sum() / g["video_mo"].sum()).round(1),
    "pct_dung_AI_bat_ky": (100 * g.apply(lambda d: ((d["chu_dong_AI"] + d["tin_bam_nut"]) > 0).mean(), include_groups=False)).round(1),
    "tin_bam_nut_TB": g["tin_bam_nut"].mean().round(2),
    "tin_tu_viet_TB": g["tin_tu_viet"].mean().round(2),
    "tra_loi_ban_hoc_AI_TB": g["tra_loi_ban_hoc_AI"].mean().round(2),
    "pct_mo_so": (100 * g["mo_so"].apply(lambda x: (x > 0).mean())).round(1),
    "pct_viet_so": (100 * g["y_viet"].apply(lambda x: (x > 0).mean())).round(1),
    "lop_AI20K_L34_pct": (100 * g["nhom_lop"].apply(lambda x: (x == "AI20K Level 3-4").mean())).round(1),
})
summ.to_csv(DASH / "segments_summary.csv", encoding="utf-8-sig")
print(summ.T.to_string())
print("\nNhóm lớp trong nhóm pro:", S[S["nhom"].str.startswith("3")]["nhom_lop"].value_counts().to_dict())
print("Pro: vào nhóm nhờ viết sổ (chu_dong_AI<3):", ((S["nhom"].str.startswith("3")) & (S["chu_dong_AI"] < 3)).sum())

# Độ nhạy ngưỡng: đổi ngưỡng chủ động 3 -> 5, ngày 2 -> 3
for nd, ca in [(2, 5), (3, 3)]:
    s2 = S.apply(lambda r: "1" if r["so_ngay"] <= nd else ("3" if (r["chu_dong_AI"] >= ca or r["y_viet"] >= 1) else "2"), axis=1)
    print(f"Ngưỡng ngày ≤{nd}, chủ động ≥{ca}: ", s2.value_counts().sort_index().to_dict())

pro = S[S["nhom"].str.startswith("3")].sort_values("chu_dong_AI", ascending=False)
print("\nTop pro theo chủ động AI:")
print(pro.head(15).to_string())
