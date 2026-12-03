"""Chặng 1 (quan sát nhịp) + Chặng 2 ngã rẽ N4 (ai dùng Sổ hiểu bài) và N5 (thế nào là quay lại).

Chạy từ thư mục gốc repo, sau 01 và 02:  python work/scripts/03_n4_n5_rhythm.py
Đầu ra: work/clean/learner_days.csv (ma_hv, ngày có hoạt động), work/clean/retention_weekly.csv
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA, OUT = ROOT / "data", ROOT / "work" / "clean"
pd.set_option("display.width", 220)


def read(name):
    return pd.read_csv(DATA / f"{name}.csv", encoding="utf-8-sig")


flag = pd.read_csv(OUT / "learners_flagged.csv", encoding="utf-8-sig")
grp = flag[flag["giu"] == 1].set_index("ma_hv")["nhom_lop"]
keep = set(grp.index)
act = pd.read_csv(OUT / "active_learners.csv", encoding="utf-8-sig")
A = set(act.loc[act["hoat_dong_A_0710"] == 1, "ma_hv"])
START = pd.Timestamp("2026-10-07")
LAUNCH = pd.Timestamp("2026-11-17")

ses, vid, chat = read("02_app_sessions"), read("04_video_events"), read("05_tutor_chat")
nbe, nbv = read("07_notebook_entries"), read("08_notebook_events")
nbe = nbe.rename(columns={"tao_luc_vn": "thoi_diem_vn"})
for d in (ses, vid, chat, nbe, nbv):
    d["t"] = pd.to_datetime(d["thoi_diem_vn"])

# ---------------------------------------------------------------- Chặng 1 · nhịp
print("=" * 70, "\nCHẶNG 1 · NHỊP: nội dung ngày học N được mở vào ngày nào (lớp AI20K Level 3-4)\n")
vo = vid[(vid["su_kien"] == "video_opened") & vid["ma_hv"].isin(keep)].copy()
vo["g"] = vo["ma_hv"].map(grp)
x = vo[vo["g"] == "AI20K Level 3-4"]
tab = x.groupby("ngay_hoc").agg(
    so_nguoi=("ma_hv", "nunique"),
    mo_som_nhat=("t", lambda s: s.min().strftime("%d/%m")),
    trung_vi=("t", lambda s: s.quantile(0.5).strftime("%d/%m")),
    p90=("t", lambda s: s.quantile(0.9).strftime("%d/%m")),
)
print(tab.to_string())

events = pd.concat([d.loc[d["ma_hv"].isin(A) & (d["t"] >= START), ["ma_hv", "t"]] for d in (ses, vid, chat, nbe, nbv)])
events["d"] = events["t"].dt.normalize()
ld = events.drop_duplicates(["ma_hv", "d"]).copy()
ld[["ma_hv", "d"]].to_csv(OUT / "learner_days.csv", index=False, encoding="utf-8-sig")
wd = ld["d"].dt.day_of_week.value_counts().sort_index()
print("\nNgười × ngày có hoạt động theo thứ (T2..CN):", dict(zip(["T2", "T3", "T4", "T5", "T6", "T7", "CN"], wd.tolist())))
hr = events["t"].dt.hour
print("Dấu vết theo khung giờ: 0–6h", (hr < 7).mean().round(3), "· 7–12h", ((hr >= 7) & (hr < 13)).mean().round(3),
      "· 13–18h", ((hr >= 13) & (hr < 19)).mean().round(3), "· 19–23h", (hr >= 19).mean().round(3))
gaps = ld.sort_values(["ma_hv", "d"]).groupby("ma_hv")["d"].diff().dt.days.dropna()
print("Khoảng cách giữa hai ngày hoạt động liên tiếp (ngày): trung vị", gaps.median(),
      "· ≤2 ngày:", f"{(gaps <= 2).mean():.1%}", "· ≤7 ngày:", f"{(gaps <= 7).mean():.1%}")

# ---------------------------------------------------------------- N4
print("\n" + "=" * 70, "\nN4 · AI LÀ NGƯỜI DÙNG SỔ HIỂU BÀI, CHIA CHO AI\n")
nbv_k, nbe_k = nbv[nbv["ma_hv"].isin(keep)], nbe[nbe["ma_hv"].isin(keep)]
opened = set(nbv_k.loc[nbv_k["su_kien"] == "so_hieu_bai_opened", "ma_hv"])
wrote = set(nbe_k["ma_hv"])
rewrote = set(nbe_k.loc[nbe_k["so_lan_nho_nhan_xet"] >= 2, "ma_hv"])
print("Nhóm lớp của người mở sổ:", pd.Series([grp[i] for i in opened]).value_counts().to_dict())
post = set(pd.concat([d.loc[d["t"] >= LAUNCH, "ma_hv"] for d in (ses, vid, chat, nbv)])) & keep
post34 = {i for i in post if grp[i] == "AI20K Level 3-4"}
denoms = {
    "Tổng tài khoản (sau N1)": keep,
    "Người hoạt động A (07/10–30/11)": A,
    "Người hoạt động từ 17/11": post,
    "Người hoạt động từ 17/11, lớp AI20K Level 3-4 (thấy được sổ)": post34,
}
print(f"{'Mẫu số':62s} {'n':>5s} {'mở sổ':>14s} {'viết ≥1 ý':>14s} {'viết lại sau nhận xét':>22s}")
for name, D in denoms.items():
    n = len(D)
    f = lambda S: f"{len(S & D)} ({100 * len(S & D) / n:.1f}%)"
    print(f"{name:62s} {n:5d} {f(opened):>14s} {f(wrote):>14s} {f(rewrote):>22s}")
print(f"\nNgười viết nhưng không mở sổ: {len(wrote - opened)} · Người mở sổ không viết: {len(opened - wrote)}")

# ---------------------------------------------------------------- N5
print("\n" + "=" * 70, "\nN5 · THẾ NÀO LÀ QUAY LẠI\n")
ss = ses[(ses["su_kien"] == "session_started") & ses["ma_hv"].isin(A) & (ses["t"] >= START)]
n_sess = ss.groupby("ma_hv").size().reindex(sorted(A)).fillna(0)
n_days = ld.groupby("ma_hv").size().reindex(sorted(A)).fillna(0)
print(f"Quay lại = ≥2 phiên (session_started) : {(n_sess >= 2).sum()}/{len(A)} = {(n_sess >= 2).mean():.1%}")
print(f"Quay lại = ≥2 ngày có hoạt động       : {(n_days >= 2).sum()}/{len(A)} = {(n_days >= 2).mean():.1%}")
print(f"  ≥2 ngày nhưng ≤1 phiên (để tab mở qua ngày / phiên không ghi): {((n_days >= 2) & (n_sess <= 1)).sum()}")
print(f"  ≥2 phiên nhưng chỉ 1 ngày (mở lại trong cùng buổi)            : {((n_sess >= 2) & (n_days == 1)).sum()}")
print(f"  0 phiên nhưng có hoạt động                                    : {(n_sess == 0).sum()}")

# Ví dụ tab để mở: video_opened 1 lần nhưng dấu vết kéo dài nhiều ngày
vv = vid[vid["ma_hv"].isin(A)].copy()
vv["luot"] = (vv["su_kien"] == "video_opened").groupby([vv["ma_hv"], vv["video"]]).cumsum()
span = vv[vv["luot"] > 0].groupby(["ma_hv", "video", "luot"])["t"].agg(lambda s: (s.max() - s.min()).total_seconds() / 3600)
print(f"  Lượt mở video có dấu vết kéo dài > 24 giờ (tab để mở): {(span > 24).sum()} lượt, của {span[span > 24].reset_index()['ma_hv'].nunique()} người")

# Retention theo tuần (nhịp: tuần học) · cohort = tuần có dấu vết đầu tiên
ld2 = ld.copy()
ld2["wk"] = ld2["d"].dt.to_period("W-SUN").dt.start_time
first = ld2.groupby("ma_hv")["wk"].min().rename("cohort")
ld2 = ld2.join(first, on="ma_hv")
ld2["k"] = ((ld2["wk"] - ld2["cohort"]).dt.days // 7).astype(int)
ret = ld2.drop_duplicates(["ma_hv", "k"]).groupby(["cohort", "k"]).size().unstack(fill_value=0)
size = ret[0]
pct = (ret.div(size, axis=0) * 100).round(1)
pct.insert(0, "n", size)
print("\nRetention tuần (≥1 ngày có hoạt động trong tuần k, cohort theo tuần đầu tiên có dấu vết):")
print(pct.to_string())
pct.to_csv(OUT / "retention_weekly.csv", encoding="utf-8-sig")

# Retention theo phiên để so ngã rẽ: cohort 09/11 (tuần lớn nhất)
c0 = pd.Timestamp("2026-11-09")
coh = set(first[first == c0].index)
ss2 = ses[(ses["su_kien"] == "session_started") & ses["ma_hv"].isin(coh)].copy()
ss2["k"] = ((ss2["t"].dt.normalize().dt.to_period("W-SUN").dt.start_time - c0).dt.days // 7)
w1_days = ld2[(ld2["ma_hv"].isin(coh)) & (ld2["k"] == 1)]["ma_hv"].nunique()
w1_sess = ss2[ss2["k"] == 1]["ma_hv"].nunique()
print(f"\nCohort tuần 09/11 (n={len(coh)}): quay lại tuần 1 theo NGÀY hoạt động = {w1_days} ({100 * w1_days / len(coh):.1f}%), "
      f"theo PHIÊN app = {w1_sess} ({100 * w1_sess / len(coh):.1f}%)")
