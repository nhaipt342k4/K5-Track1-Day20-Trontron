"""Chặng 2 · Bước 1 + 5 · Bộ metric, kiểm 3 giả thuyết, bảng tổng hợp cho dashboard.

Chạy từ thư mục gốc repo, sau 01–03:  python work/scripts/04_metrics.py
Đầu ra (chỉ số tổng hợp, không có chữ người học):
  work/clean/metrics.json            mọi con số dùng trong 2-metrics-dashboard.md và dashboard
  work/clean/pair_completion.csv     thời điểm mỗi cặp người × video đạt 90% phủ
  work/dashboard/data/*.csv          bảng tổng hợp cho từng biểu đồ
"""
from pathlib import Path
import json
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DATA, CLEAN = ROOT / "data", ROOT / "work" / "clean"
DASH = ROOT / "work" / "dashboard" / "data"
DASH.mkdir(parents=True, exist_ok=True)
START, LAUNCH, END = pd.Timestamp("2026-10-07"), pd.Timestamp("2026-11-17"), pd.Timestamp("2026-12-01")
BTN = ("giải thích giúp mình đoạn này trong bài giảng:", "Vì sao mình chọn sai câu này?")
M = {}


def read(name):
    return pd.read_csv(DATA / f"{name}.csv", encoding="utf-8-sig")


flag = pd.read_csv(CLEAN / "learners_flagged.csv", encoding="utf-8-sig")
grp = flag[flag["giu"] == 1].set_index("ma_hv")["nhom_lop"]
keep = set(grp.index)
act = pd.read_csv(CLEAN / "active_learners.csv", encoding="utf-8-sig")
A = set(act.loc[act["hoat_dong_A_0710"] == 1, "ma_hv"])
ld = pd.read_csv(CLEAN / "learner_days.csv", encoding="utf-8-sig", parse_dates=["d"])

vid, chat, videos = read("04_video_events"), read("05_tutor_chat"), read("03_videos")
nbe, nbv = read("07_notebook_entries"), read("08_notebook_events")
nbe["t"] = pd.to_datetime(nbe["tao_luc_vn"])
for d in (vid, chat, nbv):
    d["t"] = pd.to_datetime(d["thoi_diem_vn"])
dur = videos.set_index("video")["do_dai_giay"]
week = lambda s: s.dt.to_period("W-SUN").dt.start_time


# ------------------------------------------------------------------ thời điểm xem hết (90% phủ không trùng)
def parse(s):
    out = []
    if isinstance(s, str):
        for p in s.split(";"):
            if "-" in p:
                a, b = map(float, p.split("-", 1))
                if b > a:
                    out.append((a, b))
    return out


def add_cover(intervals, seg):
    intervals = [list(x) for x in intervals] + [list(seg)]
    intervals.sort()
    merged = []
    for a, b in intervals:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return merged


v = vid[vid["ma_hv"].isin(keep)].sort_values("t")
fl = v[v["su_kien"] == "video_segments_flushed"].copy()
fl["dur"] = fl["video"].map(dur)
fl = fl[fl["dur"].notna()]
rows = []
for (h, vv), g in fl.groupby(["ma_hv", "video"]):
    d = g["dur"].iloc[0]
    iv, done, maxpos = [], None, 0.0
    for t, s in zip(g["t"], g["cac_doan_da_xem"]):
        for a, b in parse(s):
            a, b = max(0, a), min(d, b)
            if b > a:
                iv = add_cover(iv, (a, b))
                maxpos = max(maxpos, b)
        if done is None and sum(b - a for a, b in iv) >= 0.9 * d:
            done = t
    rows.append({"ma_hv": h, "video": vv, "dur": d, "phu_pct": 100 * sum(b - a for a, b in iv) / d,
                 "t_xem_het": done, "intervals": iv})
pc = pd.DataFrame(rows)
pc["ngay_hoc"] = pc["video"].map(videos.set_index("video")["ngay_hoc"])
pc.drop(columns=["intervals"]).to_csv(CLEAN / "pair_completion.csv", index=False, encoding="utf-8-sig")
comp = pc[pc["t_xem_het"].notna()].copy()
comp["t_xem_het"] = pd.to_datetime(comp["t_xem_het"])

# ------------------------------------------------------------------ chat: tự viết vs bấm nút
ch = chat[chat["ma_hv"].isin(keep)].copy()
txt = ch["cau_hoc_vien_viet"].fillna("")
# Luật bấm nút (giống nhãn bam_nut ở Chặng 3): tiền tố do app tự điền, HOẶC chép nguyên một câu gợi ý
# trên slide (câu từng xuất hiện sau tiền tố nút bôi đen) mà không có tiền tố.
_norm = lambda s: s.strip().strip('"“”').strip().lower()
_all = chat["cau_hoc_vien_viet"].fillna("")
_quoted = {_norm(t[len(BTN[0]):]) for t in _all if t.startswith(BTN[0])}
ch["chep_goi_y"] = [(not t.startswith(BTN)) and _norm(t) in _quoted for t in txt]
ch["bam_nut"] = txt.str.startswith(BTN) | ch["chep_goi_y"]
chA = ch[(ch["t"] >= START) & ch["ma_hv"].isin(A)]
self_ = chA[~chA["bam_nut"]]
M["chat_tin_07_10"] = int(len(chA))
M["chat_tin_bam_nut"] = int(chA["bam_nut"].sum())
M["chat_pct_bam_nut"] = round(100 * chA["bam_nut"].mean(), 1)
M["chat_tin_chep_goi_y"] = int(chA["chep_goi_y"].sum())
M["ai_nguoi_co_tin_bat_ky"] = int(chA["ma_hv"].nunique())
M["ai_nguoi_co_tin_tu_viet"] = int(self_["ma_hv"].nunique())
M["ai_pct_tu_viet_tren_A"] = round(100 * M["ai_nguoi_co_tin_tu_viet"] / len(A), 1)
M["ai_pct_bat_ky_tren_A"] = round(100 * M["ai_nguoi_co_tin_bat_ky"] / len(A), 1)
M["ai_nguoi_chi_bam_nut"] = M["ai_nguoi_co_tin_bat_ky"] - M["ai_nguoi_co_tin_tu_viet"]
M["ai_tra_loi_ban_hoc_AI_nguoi"] = int(chA.loc[chA["kieu"] == "reply", "ma_hv"].nunique())

# ------------------------------------------------------------------ M1 activation
first = ld.groupby("ma_hv")["d"].min()
elig = first[first <= pd.Timestamp("2026-11-23")]  # đủ 7 ngày quan sát
fc = comp.groupby("ma_hv")["t_xem_het"].min()
act7 = [(h in fc.index) and (fc[h].normalize() - elig[h]).days < 7 for h in elig.index]
M["activation_mau"] = int(len(elig))
M["activation_n"] = int(sum(act7))
M["activation_pct"] = round(100 * np.mean(act7), 1)
# phương án bỏ: activation = mở video lần đầu
fo = v[v["su_kien"] == "video_opened"].groupby("ma_hv")["t"].min()
act7_open = [(h in fo.index) and (fo[h].normalize() - elig[h]).days < 7 for h in elig.index]
M["activation_mo_video_pct"] = round(100 * np.mean(act7_open), 1)

# ------------------------------------------------------------------ M2 engagement: video xem hết / người hoạt động
compA = comp[comp["ma_hv"].isin(A)]
M["video_xem_het_cap"] = int(len(compA))
M["video_xem_het_TB_nguoi"] = round(len(compA) / len(A), 2)
per = compA.groupby("ma_hv").size().reindex(sorted(A)).fillna(0)
M["video_xem_het_trung_vi"] = float(per.median())
M["nguoi_xem_het_ge1"] = int((per >= 1).sum())
M["pct_nguoi_xem_het_ge1_tren_A"] = round(100 * (per >= 1).mean(), 1)

# ------------------------------------------------------------------ M3 North Star: buổi học chủ động
# (người, ngày học) có: xem hết ≥1 video của ngày học đó  VÀ  tự tạo ý về ngày học đó
#   (tin tự viết cho AI / trả lời bạn học AI, hoặc viết ý trong sổ) — cùng tuần
comp["wk"] = week(comp["t_xem_het"])
s2 = self_[["ma_hv", "ngay_hoc", "t"]].copy()
s2["wk"] = week(s2["t"])
nb2 = nbe[nbe["ma_hv"].isin(A)][["ma_hv", "ngay_hoc", "t"]].copy()
nb2["wk"] = week(nb2["t"])
idea = pd.concat([s2, nb2]).drop_duplicates(["ma_hv", "ngay_hoc", "wk"])
cv = comp[comp["ma_hv"].isin(A)].drop_duplicates(["ma_hv", "ngay_hoc", "wk"])[["ma_hv", "ngay_hoc", "wk"]]
active_sessions = cv.merge(idea[["ma_hv", "ngay_hoc", "wk"]], on=["ma_hv", "ngay_hoc", "wk"])
ld["wk"] = week(ld["d"])
wau = ld.groupby("wk")["ma_hv"].nunique()
ns = active_sessions.groupby("wk")["ma_hv"].nunique().reindex(wau.index).fillna(0).astype(int)
nsw = pd.DataFrame({"nguoi_hoat_dong_tuan": wau, "nguoi_co_buoi_hoc_chu_dong": ns})
nsw["pct"] = (100 * nsw["nguoi_co_buoi_hoc_chu_dong"] / nsw["nguoi_hoat_dong_tuan"]).round(1)
nsw.index = nsw.index.strftime("%d/%m")
nsw.to_csv(DASH / "north_star_weekly.csv", encoding="utf-8-sig")
M["north_star_tuan"] = nsw.loc[["09/11", "16/11", "23/11"]].to_dict(orient="index")
M["north_star_tong_nguoi"] = int(active_sessions["ma_hv"].nunique())
M["north_star_pct_tren_A"] = round(100 * M["north_star_tong_nguoi"] / len(A), 1)
# phương án bỏ: không đòi xem hết, chỉ cần tự tạo ý
M["ns_chi_tu_tao_y_nguoi"] = int(idea[idea["ma_hv"].isin(A)]["ma_hv"].nunique())

# ------------------------------------------------------------------ M4 retention (từ script 03)
ret = pd.read_csv(CLEAN / "retention_weekly.csv", encoding="utf-8-sig", index_col=0)
r0911 = ret.loc[[i for i in ret.index if str(i).startswith("2026-11-09")][0]]
M["retention_cohort_0911"] = {"n": int(r0911["n"]), "tuan1": r0911["1"], "tuan2": r0911["2"]}

# ------------------------------------------------------------------ M6 Sổ hiểu bài
post34 = set(ld[(ld["d"] >= LAUNCH)]["ma_hv"]) & {h for h in keep if grp[h] == "AI20K Level 3-4"}
nb_open = set(nbv.loc[(nbv["su_kien"] == "so_hieu_bai_opened") & nbv["ma_hv"].isin(keep), "ma_hv"])
nb_write = set(nbe.loc[nbe["ma_hv"].isin(keep), "ma_hv"])
nb_rew = set(nbe.loc[nbe["ma_hv"].isin(keep) & (nbe["so_lan_nho_nhan_xet"] >= 2), "ma_hv"])
M["so_mau_so"] = len(post34)
M["so_mo"], M["so_viet"], M["so_viet_lai"] = len(nb_open & post34), len(nb_write & post34), len(nb_rew & post34)
M["so_pct_viet"] = round(100 * M["so_viet"] / M["so_mau_so"], 1)
M["so_pct_viet_lai_tren_viet"] = round(100 * M["so_viet_lai"] / M["so_viet"], 1)
e = nbe[nbe["ma_hv"].isin(keep)]
M["so_y_viet"] = int(len(e))
M["so_y_viet_lai"] = int((e["so_lan_nho_nhan_xet"] >= 2).sum())

# ------------------------------------------------------------------ canh chừng
lan = chA["lan_hoi_thu_ve_cung_cau"].dropna()
M["hoi_lai_cung_cau_pct"] = round(100 * (lan >= 2).mean(), 1)
M["hoi_lai_cung_cau_mau"] = int(len(lan))
lat = chA["do_tre_ms"].dropna()
M["do_tre_p50_s"] = round(lat.median() / 1000, 1)
M["do_tre_p90_s"] = round(lat.quantile(0.9) / 1000, 1)
vp = pd.read_csv(CLEAN / "video_pairs.csv", encoding="utf-8-sig")
M["ended_nhung_phu_duoi_90"] = int(((vp["co_ended"] == 1) & (vp["phu_pct"] < 90)).sum())
M["ended_tong"] = int(vp["co_ended"].sum())

# ------------------------------------------------------------------ H1: tự viết tin tuần đầu -> quay lại tuần 1
c0 = pd.Timestamp("2026-11-09")
coh = set(first[(first >= c0) & (first < c0 + pd.Timedelta(days=7))].index)
w0_self = set(self_[(self_["t"] >= c0) & (self_["t"] < c0 + pd.Timedelta(days=7))]["ma_hv"]) & coh
w0_comp = set(comp[(comp["t_xem_het"] >= c0) & (comp["t_xem_het"] < c0 + pd.Timedelta(days=7))]["ma_hv"]) & coh
back = set(ld[(ld["d"] >= c0 + pd.Timedelta(days=7)) & (ld["d"] < c0 + pd.Timedelta(days=14))]["ma_hv"]) & coh
def rate(S): return {"n": len(S), "quay_lai": len(S & back), "pct": round(100 * len(S & back) / max(1, len(S)), 1)}
M["H1"] = {
    "tu_viet_tuan0": rate(w0_self), "khong_tu_viet_tuan0": rate(coh - w0_self),
    "xem_het_va_tu_viet": rate(w0_self & w0_comp), "xem_het_khong_tu_viet": rate(w0_comp - w0_self),
}

# ------------------------------------------------------------------ H2: viết sổ -> xem hết nhiều hơn sau 17/11
compP = comp[comp["t_xem_het"] >= LAUNCH]
cnt = compP.groupby("ma_hv").size()
def vids(S):
    x = cnt.reindex(sorted(S)).fillna(0)
    return {"n": len(S), "TB_video_xem_het_sau_17_11": round(x.mean(), 2), "trung_vi": float(x.median())}
# trước 17/11 của cùng nhóm, để xem khác biệt có sẵn từ trước không
compB = comp[(comp["t_xem_het"] < LAUNCH) & (comp["t_xem_het"] >= pd.Timestamp("2026-11-09"))]
cntB = compB.groupby("ma_hv").size()
def before(S):
    return round(cntB.reindex(sorted(S)).fillna(0).mean(), 2)
groups = {"viet_so": nb_write & post34, "mo_khong_viet": (nb_open - nb_write) & post34, "khong_mo": post34 - nb_open}
M["H2"] = {k: {**vids(S), "TB_xem_het_09_16_11": before(S)} for k, S in groups.items()}

# ------------------------------------------------------------------ H3 + biểu đồ B: vị trí hỏi AI vs chỗ bỏ dở
base = ch["video"].fillna("").str.split("/").str[-1].str.replace(".txt", "", regex=False)
ch["video03"] = base.where(base.isin(dur.index))
M["chat_noi_duoc_video03_pct"] = round(100 * ch.loc[ch["video"].notna(), "video03"].notna().mean(), 1)
q = ch[ch["video03"].notna() & ch["vi_tri_trong_video_giay"].notna() & (ch["t"] >= START) & ch["ma_hv"].isin(A)].copy()
q["d"] = q["video03"].map(dur)
q = q[q["vi_tri_trong_video_giay"] <= q["d"] * 1.02]
q["pct"] = (100 * q["vi_tri_trong_video_giay"] / q["d"]).clip(0, 100)
q[["ngay_hoc", "video03", "pct", "bam_nut"]].to_csv(DASH / "ai_question_positions.csv", index=False, encoding="utf-8-sig")
M["H3_tin_dinh_vi_duoc"] = int(len(q))

# drop-off: trong các cặp đã phát ≥1 giây, % cặp có phủ điểm x%
played = pc[(pc["ma_hv"].isin(A)) & (pc["phu_pct"] > 0)]
xs = np.arange(0, 101, 5)
cov = []
for x in xs:
    pos = played["dur"] * min(x, 99.5) / 100
    hit = [any(a <= p <= b for a, b in iv) for iv, p in zip(played["intervals"], pos)]
    cov.append(100 * np.mean(hit))
drop = pd.DataFrame({"moc_pct": xs, "pct_cap_con_xem": np.round(cov, 1)})
drop.to_csv(DASH / "video_dropoff.csv", index=False, encoding="utf-8-sig")
M["dropoff_mau_cap"] = int(len(played))
M["dropoff"] = dict(zip(map(int, xs), np.round(cov, 1).tolist()))
# H3: tin hỏi theo phần năm của video vs mức rơi ở từng phần năm
qq = q[~q["bam_nut"]]
bins = pd.cut(qq["pct"], [0, 20, 40, 60, 80, 100.01], right=False, include_lowest=True).value_counts(normalize=True).sort_index()
M["H3_tin_tu_viet_theo_phan_nam_pct"] = [round(100 * x, 1) for x in bins.tolist()]
M["H3_roi_theo_phan_nam_diem"] = [round(cov[i] - cov[i + 4], 1) for i in range(0, 20, 4)]
byday = q.groupby("ngay_hoc").size()
M["H3_tin_theo_ngay_hoc_top"] = byday.sort_values(ascending=False).head(5).to_dict()

# ------------------------------------------------------------------ Sổ hiểu bài theo ngày từ 17/11
nbk = nbv[nbv["ma_hv"].isin(keep)].copy()
nbk["d"] = nbk["t"].dt.normalize()
daily = pd.DataFrame({
    "mo_so": nbk[nbk["su_kien"] == "so_hieu_bai_opened"].groupby("d")["ma_hv"].nunique(),
    "duoc_nhan_xet": nbk[nbk["su_kien"] == "so_hieu_bai_reviewed"].groupby("d")["ma_hv"].nunique(),
    "viet_lai_sau_nhan_xet": nbk[(nbk["su_kien"] == "so_hieu_bai_reviewed") & (nbk["lan_nho_nhan_xet"] >= 2)].groupby("d")["ma_hv"].nunique(),
}).fillna(0).astype(int)
daily.index = daily.index.strftime("%d/%m")
daily.to_csv(DASH / "notebook_daily.csv", encoding="utf-8-sig")

# ------------------------------------------------------------------ tuần: người hoạt động theo tuần (cho thẻ so sánh)
M["nguoi_hoat_dong_A"] = len(A)
M["wau"] = {k.strftime("%d/%m"): int(x) for k, x in wau.items()}

(CLEAN / "metrics.json").write_text(json.dumps(M, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
print(json.dumps(M, ensure_ascii=False, indent=1, default=str))
