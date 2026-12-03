"""Chặng 2 · Bước 3 · Ngã rẽ N2 (ai là người hoạt động, khoảng nào) và N3 (thế nào là xem hết).

Chạy từ thư mục gốc repo:  python work/scripts/02_n2_n3.py
Cần chạy 01_filter_accounts.py trước (đọc work/clean/learners_flagged.csv).
Đầu ra (không chứa chữ người học):
  work/clean/active_learners.csv      ma_hv và cờ hoạt động theo từng phương án N2
  work/clean/video_pairs.csv          mỗi cặp người × video: độ phủ, xem hết theo từng luật
  work/clean/handcheck_sample.csv     10 cặp ngẫu nhiên để kiểm tay (Bước 4)
  work/clean/handcheck_events.csv     toàn bộ dấu vết video của 10 cặp đó
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "work" / "clean"
SEED = 20  # hạt giống ngẫu nhiên cho mẫu kiểm tay


def read(name):
    return pd.read_csv(DATA / f"{name}.csv", encoding="utf-8-sig")


keep = pd.read_csv(OUT / "learners_flagged.csv", encoding="utf-8-sig")
keep_ids = set(keep.loc[keep["giu"] == 1, "ma_hv"])

ses, vid, chat, cls = read("02_app_sessions"), read("04_video_events"), read("05_tutor_chat"), read("06_ai_classmate_messages")
nbe, nbv, videos = read("07_notebook_entries"), read("08_notebook_events"), read("03_videos")
nbe = nbe.rename(columns={"tao_luc_vn": "thoi_diem_vn"})

for d in (ses, vid, chat, cls, nbe, nbv):
    d["t"] = pd.to_datetime(d["thoi_diem_vn"])

pd.set_option("display.width", 220)

# =====================================================================  N2
print("=" * 70, "\nN2 · AI LÀ NGƯỜI HOẠT ĐỘNG, TRONG KHOẢNG NÀO\n")
# Ngày bắt đầu ghi của từng file (giờ VN)
for n, d in [("02 sessions", ses), ("04 video", vid), ("05 chat", chat), ("06 classmate", cls), ("08 notebook", nbv)]:
    print(f"  {n:14s} {d['t'].min():%d/%m %H:%M}  ->  {d['t'].max():%d/%m}")

START_COMMON = pd.Timestamp("2026-10-07")  # ngày cuối cùng trong các file 02,04,05,06 bắt đầu ghi
END = pd.Timestamp("2026-12-01")

# Dấu vết do NGƯỜI HỌC chủ động tạo: 02, 04, 05, 07, 08.
# 06 (bạn học AI tự lên tiếng) do hệ thống sinh khi video đang chạy -> không tự tính là hoạt động.
user_sources = {"02": ses, "04": vid, "05": chat, "07": nbe, "08": nbv}


def active_ids(sources, start=None, end=END):
    ids = set()
    for d in sources.values():
        m = d["t"] < end
        if start is not None:
            m &= d["t"] >= start
        ids |= set(d.loc[m, "ma_hv"])
    return ids & keep_ids


A_ids = active_ids(user_sources, START_COMMON)                   # chọn
B_ids = active_ids({**user_sources, "06": cls})                   # bỏ: mọi file, mọi lúc
B2_ids = active_ids(user_sources)                                  # biến thể: mọi file người học, mọi lúc
S_ids = active_ids({"02": ses}, START_COMMON)                     # biến thể: chỉ phiên app
S_all = active_ids({"02": ses})
chat_ids_all = set(chat["ma_hv"]) & keep_ids
chat_no_session = chat_ids_all - S_all
only06 = (set(cls["ma_hv"]) & keep_ids) - B2_ids

print(f"\n  Tài khoản giữ sau N1                         : {len(keep_ids)}")
print(f"  [A] Có dấu vết người học, 07/10–30/11 (CHỌN) : {len(A_ids)}")
print(f"  [B] Có dấu vết ở bất kỳ file nào, 10/09–30/11: {len(B_ids)}")
print(f"      (B không tính 06)                        : {len(B2_ids)}")
print(f"      Chỉ có dấu vết 06 (hệ thống sinh)         : {len(only06)}")
print(f"  [S] Chỉ tính người có phiên app (02), 07/10+ : {len(S_ids)}")
print(f"  Người có chat nhưng không có phiên app nào  : {len(chat_no_session)} / {len(chat_ids_all)} người chat")
only_before = B2_ids - A_ids
print(f"  Người chỉ hoạt động trước 07/10 (A bỏ mất)   : {len(only_before)}")

# Hệ quả: tỷ lệ "dùng trợ giảng AI" theo cách ghép tử/mẫu
chat_in = set(chat.loc[chat["t"] >= START_COMMON, "ma_hv"]) & keep_ids
print("\n  % dùng trợ giảng AI (có ≥1 tin chat):")
print(f"    A: chat 07/10+ / hoạt động 07/10+            = {len(chat_in)}/{len(A_ids)} = {100*len(chat_in)/len(A_ids):.1f}%")
print(f"    B: chat mọi lúc / hoạt động mọi lúc          = {len(chat_ids_all)}/{len(B_ids)} = {100*len(chat_ids_all)/len(B_ids):.1f}%")
print(f"    SAI: chat mọi lúc / hoạt động 07/10+ (lệch kỳ) = {len(chat_ids_all)}/{len(A_ids)} = {100*len(chat_ids_all)/len(A_ids):.1f}%")
print(f"    SAI: chat mọi lúc / chỉ người có phiên 02     = {len(chat_ids_all & S_all)}/{len(S_all)} = {100*len(chat_ids_all & S_all)/len(S_all):.1f}%")

act = pd.DataFrame({"ma_hv": sorted(keep_ids)})
act["hoat_dong_A_0710"] = act["ma_hv"].isin(A_ids).astype(int)
act["hoat_dong_B_moi_luc"] = act["ma_hv"].isin(B_ids).astype(int)
act["co_phien_02"] = act["ma_hv"].isin(S_all).astype(int)
act.to_csv(OUT / "active_learners.csv", index=False, encoding="utf-8-sig")

# =====================================================================  N3
print("\n" + "=" * 70, "\nN3 · THẾ NÀO LÀ XEM HẾT\n")
v = vid[vid["ma_hv"].isin(keep_ids)].sort_values(["ma_hv", "video", "t"]).copy()
dur = videos.set_index("video")["do_dai_giay"]
v["dur"] = v["video"].map(dur)


def parse(s):
    out = []
    if isinstance(s, str):
        for p in s.split(";"):
            p = p.strip()
            if "-" in p:
                a, b = p.split("-", 1)
                a, b = float(a), float(b)
                if b > a:
                    out.append((a, b))
    return out


def union_len(segs, d):
    segs = sorted((max(0, a), min(d, b)) for a, b in segs if min(d, b) > max(0, a))
    tot, cur_a, cur_b = 0.0, None, None
    for a, b in segs:
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                tot += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        tot += cur_b - cur_a
    return tot


v["segs"] = v["cac_doan_da_xem"].map(parse)
# Mỗi lần mở video bắt đầu một "lượt": đánh số lượt trong từng cặp người × video
v["luot"] = (v["su_kien"] == "video_opened").groupby([v["ma_hv"], v["video"]]).cumsum()


def summarize(g, d):
    segs = [s for lst in g["segs"] for s in lst]
    raw = sum(b - a for a, b in segs)
    return pd.Series({
        "so_lan_mo": int((g["su_kien"] == "video_opened").sum()),
        "co_ended": int((g["su_kien"] == "video_ended").any()),
        "giay_phat_cong_thang": raw,
        "giay_phu_khong_trung": union_len(segs, d) if pd.notna(d) else float("nan"),
        "so_lan_tua": int((g["su_kien"] == "video_seeked").sum()),
        "tua_toi_cuoi": int(((g["su_kien"] == "video_seeked") & (g["tua_den_giay"] >= 0.9 * d)).any()) if pd.notna(d) else 0,
    })


pairs = v.groupby(["ma_hv", "video"]).apply(lambda g: summarize(g, g["dur"].iloc[0]), include_groups=False).reset_index()
pairs["do_dai_giay"] = pairs["video"].map(dur)
pairs["phu_pct"] = 100 * pairs["giay_phu_khong_trung"] / pairs["do_dai_giay"]
pairs["cong_thang_pct"] = 100 * pairs["giay_phat_cong_thang"] / pairs["do_dai_giay"]
known = pairs[pairs["do_dai_giay"].notna()].copy()

print(f"  Cặp người × video (sau N1)      : {len(pairs)}  (thiếu độ dài video: {len(pairs) - len(known)} cặp, loại khỏi mẫu số)")
print(f"  Lượt mở video (video_opened)    : {int((v['su_kien'] == 'video_opened').sum())}")
print(f"  Mẫu số N3 = {len(known)} cặp có độ dài video\n")

K = len(known)
rules = {
    "R1 có sự kiện video_ended": known["co_ended"] == 1,
    "R2 phủ không trùng ≥ 90% (CHỌN)": known["phu_pct"] >= 90,
    "R2b phủ không trùng ≥ 80%": known["phu_pct"] >= 80,
    "R2c phủ không trùng ≥ 95%": known["phu_pct"] >= 95,
    "R3 cộng thẳng (tính trùng) ≥ 90%": known["cong_thang_pct"] >= 90,
}
for name, m in rules.items():
    known[name.split()[0]] = m.astype(int)
    print(f"  {name:36s}: {m.sum():5d}/{K} = {100 * m.mean():5.1f}%")

over100 = (known["cong_thang_pct"] > 100).sum()
print(f"\n  Cộng thẳng > 100% độ dài video   : {over100} cặp ({100 * over100 / K:.1f}%)  <- bằng chứng đoạn trùng")
print(f"  Max cộng thẳng                   : {known['cong_thang_pct'].max():.0f}% ; max phủ không trùng: {known['phu_pct'].max():.0f}%")

fake = known[(known["co_ended"] == 1) & (known["phu_pct"] < 90)]
fake50 = known[(known["co_ended"] == 1) & (known["phu_pct"] < 50)]
print(f"\n  Có video_ended nhưng phủ < 90%   : {len(fake)} / {known['co_ended'].sum()} cặp có ended ({100 * len(fake) / known['co_ended'].sum():.1f}%)")
print(f"  Có video_ended nhưng phủ < 50%   : {len(fake50)}")
print(f"     trong đó có tua tới ≥90% video: {fake50['tua_toi_cuoi'].sum()}")
miss = known[(known["co_ended"] == 0) & (known["phu_pct"] >= 90)]
print(f"  Phủ ≥ 90% nhưng KHÔNG có ended   : {len(miss)}  (dừng trước giây cuối / rời trang)")

# Đơn vị: theo lượt mở thay vì theo cặp
per_open = v[v["luot"] > 0].groupby(["ma_hv", "video", "luot"]).agg(
    ended=("su_kien", lambda s: (s == "video_ended").any()),
    dur=("dur", "first"),
    segs=("segs", lambda s: [x for lst in s for x in lst]),
).reset_index()
per_open = per_open[per_open["dur"].notna()]
per_open["phu_pct"] = [100 * union_len(sg, d) / d for sg, d in zip(per_open["segs"], per_open["dur"])]
O = len(per_open)
print(f"\n  Đơn vị = LƯỢT MỞ ({O} lượt):")
print(f"    có ended trong lượt            : {per_open['ended'].sum()}/{O} = {100 * per_open['ended'].mean():.1f}%")
print(f"    phủ ≥ 90% trong lượt           : {(per_open['phu_pct'] >= 90).sum()}/{O} = {100 * (per_open['phu_pct'] >= 90).mean():.1f}%")
print(f"  Đơn vị = CẶP ({K} cặp), phủ ≥ 90%  : {100 * known['R2'].mean():.1f}%  (cặp gộp mọi lượt, người xem nối nhiều lần vẫn tính hết)")

# Người học: % người xem hết ≥ 1 video
lr = known.groupby("ma_hv")[["R1", "R2"]].max()
print(f"\n  Người có mở video (sau N1, có độ dài): {len(lr)}")
print(f"    xem hết ≥1 video theo R2 : {lr['R2'].sum()} = {100 * lr['R2'].mean():.1f}%")
print(f"    xem hết ≥1 video theo R1 : {lr['R1'].sum()} = {100 * lr['R1'].mean():.1f}%")

known.drop(columns=[]).to_csv(OUT / "video_pairs.csv", index=False, encoding="utf-8-sig")

# Kiểm tay: 10 cặp ngẫu nhiên, lấy phân tầng cho có cả hai luật bất đồng
sample = known.sample(10, random_state=SEED)
sample[["ma_hv", "video", "do_dai_giay", "so_lan_mo", "co_ended", "phu_pct", "cong_thang_pct", "R2"]].assign(
    ket_luan_tay="", khop="", ghi_chu="").to_csv(OUT / "handcheck_sample.csv", index=False, encoding="utf-8-sig")
ev_cols = ["ma_hv", "video", "thoi_diem_vn", "su_kien", "mo_tu_giay", "cac_doan_da_xem", "ly_do_ghi",
           "so_lan_dung", "so_lan_chuyen_tab", "toc_do_phat", "tua_tu_giay", "tua_den_giay", "tua_qua_cau_hoi"]
ev = v.merge(sample[["ma_hv", "video"]], on=["ma_hv", "video"])[ev_cols]
ev.to_csv(OUT / "handcheck_events.csv", index=False, encoding="utf-8-sig")
print(f"\n  Mẫu kiểm tay (seed={SEED}): {len(sample)} cặp, {len(ev)} dòng dấu vết -> work/clean/handcheck_*.csv")
print(sample[["ma_hv", "video", "so_lan_mo", "co_ended", "phu_pct", "cong_thang_pct"]].round(1).to_string(index=False))
