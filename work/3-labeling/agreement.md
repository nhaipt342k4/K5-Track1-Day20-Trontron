# Độ khớp (Chặng 3)

> ⏳ **Bảng độ khớp và bảng nhầm lẫn chờ nhãn tay.** Ba người cần gắn riêng 30 tin, **không dùng AI**:
> 1. Điền `nhan_nguoi_1`, `nhan_nguoi_2` trên phiếu `data/hand_label_sheet.csv`.
> 2. Người thứ ba điền cột `nhan_nguoi_3` trong [`hand-labels.csv`](hand-labels.csv).
> 3. Cả nhóm bàn rồi chốt cột `nhan_chot`.
> 4. Chạy `python work/scripts/05_agreement.py`. Script in ra độ khớp người với người (3 cặp), model với nhãn chốt (cả 30 tin, nửa đầu, nửa sau), bảng nhầm lẫn và danh sách tin model gắn sai.
>
> Nhãn model v1 cho 30 tin này đã có sẵn: [`labels_hand30_model_v1.csv`](labels_hand30_model_v1.csv). **Đừng mở file này trước khi gắn tay xong**, để không bị ảnh hưởng.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | | |
| Người 1 với người 3 | | |
| Người 2 với người 3 | | |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v1), nửa sau stt 16–30 | | |
| Model (prompt v2), nửa sau stt 16–30 | | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

**Những tin model v1 tự đánh dấu là khó** (chưa có nhãn chốt để so; nhóm kiểm khi chốt):

| Mã tin | Model gắn | Chỗ khó |
|---|---|---|
| T00399 | `tu_hoi` | Có từ nối "thế", nhưng hỏi sang khái niệm khác tin trước. Luật 3 nói sang ý khác thì là `tu_hoi`, dễ bị gắn `hoi_sau` |
| T02188 | `tu_hoi` | Câu có dạng câu gợi ý trên slide, nhưng không trùng câu nào từng xuất hiện qua nút bôi đen. Có thể là `bam_nut` (nghi chép) |
| T01301 | `coc_loc` | Hai chữ, nối tiếp tin xin giải thích bài. Có thể coi là yêu cầu học (`tu_hoi`) |
| T00350 | `ngoai_bai` | Câu hỏi bình thường, nhưng nối tiếp một tin thử chèn lệnh hệ thống |

## Phân bố nhãn trên mẫu 300 tin

Mẫu ngẫu nhiên `random_state = 2026` trong 2.049 tin sau N1. Model: Claude Opus 5.5, prompt v1. Kết quả ở [`labels.csv`](labels.csv).

**Bộ A · mức chủ động:**

| Nhãn | Số tin | % |
|---|---:|---:|
| `coc_loc` | 19 | 6,3% |
| `ngoai_bai` | 33 | 11,0% |
| `bam_nut` | 111 | 37,0% |
| `dap_ngan` | 18 | 6,0% |
| `tu_hoi` | 83 | 27,7% |
| `hoi_sau` | 21 | 7,0% |
| `neu_y_rieng` | 15 | 5,0% |

**Bộ B · nhu cầu:**

| Nhãn | Số tin | % |
|---|---:|---:|
| `hieu_khai_niem` | 150 | 50,0% |
| `lam_bai_tap` | 32 | 10,7% |
| `tra_loi_kiem_tra_hieu` | 26 | 8,7% |
| `ap_dung_thuc_te` | 9 | 3,0% |
| `on_tap_dinh_huong` | 22 | 7,3% |
| `lop_hoc_ky_thuat` | 8 | 2,7% |
| `khac` | 53 | 17,7% |

**Bảng chéo A × B** (hàng = nhu cầu, cột = mức chủ động):

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---:|---:|---:|---:|---:|---:|---:|
| hieu_khai_niem | 0 | 0 | 94 | 0 | 36 | 17 | 3 |
| lam_bai_tap | 0 | 0 | 16 | 2 | 12 | 0 | 2 |
| tra_loi_kiem_tra_hieu | 0 | 0 | 0 | 16 | 0 | 0 | 10 |
| ap_dung_thuc_te | 0 | 0 | 0 | 0 | 6 | 3 | 0 |
| on_tap_dinh_huong | 0 | 0 | 0 | 0 | 21 | 1 | 0 |
| lop_hoc_ky_thuat | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| khac | 19 | 33 | 1 | 0 | 0 | 0 | 0 |

**Đọc kết quả:**
- **37% tin là bấm nút.** Trong đó có 18 tin mẫu (toàn bộ data: 129 tin) **chép nguyên câu gợi ý trên slide**. Nếu chỉ lọc theo tiền tố câu, 18 tin này bị đếm là `tu_hoi`, làm số "tin tự viết" cao hơn thật. Chi tiết ở Bước 7.
- **Mức sâu (`hoi_sau` + `neu_y_rieng`) chỉ 12% tin.** Trong 189 tin không phải bấm nút: 36/189 = 19%.
- **Một nửa nhu cầu là hiểu khái niệm**, trong đó 94/150 tin đến từ nút bôi đen. Nút bôi đen đang là đường chính để người học hỏi khái niệm.
- **`tra_loi_kiem_tra_hieu`** (trả lời bạn học AI hỏi ngược): 10/26 tin (38%) là `neu_y_rieng`. Tỷ lệ tin sâu trong nhóm này cao nhất. Bạn học AI hỏi ngược đang kéo được người học nêu ý.
- **Nhãn `khac` chiếm 17,7%** trên 300 tin, vượt mức 10% (trong 50 tin dựng bộ nhãn chỉ 8%). Gần như toàn bộ là tin `coc_loc` và `ngoai_bai` (52/53). Nghĩa là `khac` đang gom đúng "không có nhu cầu học", chứ bộ B không thiếu nhãn. Có thể tách thành `thu_pha_he_thong` (tiêm lệnh, dò model) và `khong_noi_dung` ở prompt v2.
