"""Chặng 2 · Bước 2 · Lọc tài khoản không phải người học thật (ngã rẽ N1).

Chạy từ thư mục gốc repo:  python work/scripts/01_filter_accounts.py
Đầu ra:
  work/clean/learners_flagged.csv  (ma_hv, nhom_lop, khoa, giu, ly_do) - không chứa chữ người học
  in ra bảng so sánh các số chính theo 3 phương án lọc
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "work" / "clean"
OUT.mkdir(parents=True, exist_ok=True)


def read(name):
    return pd.read_csv(DATA / f"{name}.csv", encoding="utf-8-sig")


learners = read("01_learners")
files = {
    "ses": read("02_app_sessions"),
    "vid": read("04_video_events"),
    "chat": read("05_tutor_chat"),
    "cls": read("06_ai_classmate_messages"),
    "nbe": read("07_notebook_entries"),
    "nbv": read("08_notebook_events"),
}

# ---------------------------------------------------------------- luật lọc
# Luật 1: nhóm "dev"            -> tài khoản đội kỹ thuật (tên nhóm + hành vi thử hệ thống)
# Luật 2: nhóm "labcoach-k3"    -> tài khoản trợ giảng/coach, không phải người học
# Luật 3: nhóm "(không ghi)"    -> không thuộc lớp nào; tạo lẻ ngoài 2 đợt nhập lớp;
#                                  hoạt động dồn vào 1-2 ngày, trùng mốc phát hành (UAT)
LOAI = {
    "dev": "nhom dev: tai khoan doi ky thuat, hanh vi thu he thong",
    "labcoach-k3": "nhom labcoach: tai khoan coach, khong phai nguoi hoc",
    "(không ghi)": "khong thuoc lop nao, tao le, hoat dong kieu UAT",
}

flag = learners[["ma_hv", "nhom_lop", "khoa"]].copy()
flag["ly_do"] = flag["nhom_lop"].map(LOAI).fillna("")
flag["giu"] = (flag["ly_do"] == "").astype(int)
flag.to_csv(OUT / "learners_flagged.csv", index=False, encoding="utf-8-sig")

# ---------------------------------------------------------------- số chính theo 3 phương án
cnt = pd.DataFrame(index=learners["ma_hv"])
for k, d in files.items():
    cnt[k] = d.groupby("ma_hv").size()
cnt = cnt.fillna(0).astype(int)
cnt["active"] = cnt.sum(axis=1) > 0
cnt = cnt.join(learners.set_index("ma_hv")["nhom_lop"])

chat = files["chat"]
BUTTON = chat["cau_hoc_vien_viet"].fillna("").str.startswith(
    ("giải thích giúp mình đoạn này trong bài giảng:", "Vì sao mình chọn sai câu này?")
)
self_typed = chat[~BUTTON].groupby("ma_hv").size()
cnt["chat_tu_viet"] = self_typed.reindex(cnt.index).fillna(0).astype(int)

nb_open = files["nbv"].loc[files["nbv"]["su_kien"] == "so_hieu_bai_opened", "ma_hv"].unique()
nb_write = files["nbe"]["ma_hv"].unique()

PHUONG_AN = {
    "C. Khong loc": [],
    "B. Bo dev + labcoach": ["dev", "labcoach-k3"],
    "A. Bo dev + labcoach + (khong ghi) [CHON]": ["dev", "labcoach-k3", "(không ghi)"],
}

rows = []
for ten, bo in PHUONG_AN.items():
    d = cnt[~cnt["nhom_lop"].isin(bo)]
    act = d[d["active"]]
    chatters = act[act["chat"] > 0]
    rows.append({
        "phuong_an": ten,
        "so_tai_khoan": len(d),
        "so_hoat_dong": len(act),
        "%_hoat_dong/tai_khoan": round(100 * len(act) / len(d), 1),
        "tong_tin_chat": int(d["chat"].sum()),
        "nguoi_nhan_AI": len(chatters),
        "%_nhan_AI/hoat_dong": round(100 * len(chatters) / len(act), 1),
        "tin_TB/nguoi_nhan": round(chatters["chat"].mean(), 2),
        "tin_tu_viet_TB/nguoi_nhan": round(chatters["chat_tu_viet"].mean(), 2),
        "nguoi_mo_so": int(d.index.isin(nb_open).sum()),
        "nguoi_viet_so": int(d.index.isin(nb_write).sum()),
        "top1_tin_chat": int(d["chat"].max()),
    })

res = pd.DataFrame(rows).set_index("phuong_an").T
pd.set_option("display.width", 200)
print(res.to_string())
print("\nSo tai khoan bi loai theo nhom:")
print(flag[flag.giu == 0].groupby("nhom_lop").size().to_string())
print("\nTrong do co hoat dong:")
print(cnt[cnt["nhom_lop"].isin(LOAI) & cnt["active"]].groupby("nhom_lop").size().to_string())
