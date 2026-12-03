"""Chặng 3 · Bước 6 · Độ khớp người-người, người-model, bảng nhầm lẫn.

Chạy SAU KHI nhóm điền nhan_nguoi_1/2/3 và nhan_chot vào work/3-labeling/hand-labels.csv:
    python work/scripts/05_agreement.py [file_nhan_model]
Mặc định so với work/3-labeling/labels_hand30_model_v1.csv.
Nửa đầu (stt 1-15) dùng để sửa prompt; nửa sau (stt 16-30) để đo lại sau khi sửa.
"""
import sys
from itertools import combinations
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
LAB = ROOT / "work" / "3-labeling"
LABELS = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
model_file = Path(sys.argv[1]) if len(sys.argv) > 1 else LAB / "labels_hand30_model_v1.csv"

h = pd.read_csv(LAB / "hand-labels.csv", dtype=str).fillna("")
m = pd.read_csv(model_file, dtype=str)[["ma_tin", "nhan_A"]].rename(columns={"nhan_A": "model"})
d = h.merge(m, on="ma_tin", how="left")
d["stt"] = d["stt"].astype(int)

people = [c for c in ["nhan_nguoi_1", "nhan_nguoi_2", "nhan_nguoi_3"] if (d[c] != "").all()]
if len(people) < 2 or (d["nhan_chot"] == "").any():
    sys.exit("Chưa đủ nhãn tay: cần ít nhất 2 cột nhan_nguoi_* và cột nhan_chot điền đủ 30 dòng.")

print("Người với người (trước khi chốt):")
for a, b in combinations(people, 2):
    k = (d[a] == d[b]).sum()
    print(f"  {a} vs {b}: {k}/30 = {100 * k / 30:.1f}%")

def agree(sub, name):
    k = (sub["model"] == sub["nhan_chot"]).sum()
    print(f"  {name}: {k}/{len(sub)} = {100 * k / len(sub):.1f}%")

print(f"\nModel ({model_file.name}) với nhãn chốt:")
agree(d, "cả 30 tin")
agree(d[d["stt"] <= 15], "nửa đầu stt 1-15 (dùng để sửa prompt)")
agree(d[d["stt"] > 15], "nửa sau stt 16-30 (dùng để đo lại)")

print("\nBảng nhầm lẫn (hàng = nhãn chốt, cột = model):")
cm = pd.crosstab(d["nhan_chot"], d["model"]).reindex(index=LABELS, columns=LABELS, fill_value=0)
print(cm.to_string())

print("\nTin model gắn sai:")
print(d.loc[d["model"] != d["nhan_chot"], ["stt", "ma_tin", "nhan_chot", "model"]].to_string(index=False))
