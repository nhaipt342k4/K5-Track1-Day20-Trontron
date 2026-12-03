# Độ khớp (Chặng 3)

**Nhãn tay:** ba người gắn riêng 30 tin trên phiếu, không dùng AI. Người 1 = Trần Thị Hà Anh, người 2 = Đào Kiên Cường, người 3 = Phùng Thị Nhài. 4 tin lệch được chốt theo đa số 2/3, lý do ghi ở cột `ghi_chu` của [`hand-labels.csv`](hand-labels.csv). Số dưới đây in ra từ `python work/scripts/05_agreement.py [file_nhan_model]`.

**Model:** Claude Opus 5.5 (`claude-opus-5-5`) trong Claude Code. v1: [`labels_hand30_model_v1.csv`](labels_hand30_model_v1.csv). v2: [`labels_hand30_model_v2.csv`](labels_hand30_model_v2.csv).

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 26/30 | 86,7% |
| Người 1 với người 3 | 28/30 | 93,3% |
| Người 2 với người 3 | 28/30 | 93,3% |
| Model (prompt v1) với nhãn chốt | 23/30 | 76,7% |
| Model (prompt v1), nửa đầu stt 1–15 | 14/15 | 93,3% |
| Model (prompt v1), nửa sau stt 16–30 | 9/15 | 60,0% |
| Model (prompt v2), nửa sau stt 16–30 | 10/15 | 66,7% |

**Ba người lệch nhau ở 4 tin**, đều ở các ranh giới mà luật còn mơ hồ:

| Mã tin | Hà Anh | Kiên Cường | Nhài | Chốt | Ranh giới |
|---|---|---|---|---|---|
| T00288 | tu_hoi | hoi_sau | tu_hoi | tu_hoi | Có từ nối "thế" nhưng hỏi lại y câu trước (luật 3) |
| T00404 | coc_loc | ngoai_bai | ngoai_bai | ngoai_bai | Bảo AI im lặng: không có nội dung, hay có nội dung nhưng không để học (luật 6) |
| T01097 | dap_ngan | neu_y_rieng | dap_ngan | dap_ngan | Trả lời đúng ý nhưng không nêu lý do (luật 8) |
| T01301 | tu_hoi | hoi_sau | hoi_sau | hoi_sau | Hai chữ nối tiếp tin xin giải thích bài: là hỏi mới hay hỏi tiếp |

Hai ranh giới lệch nhiều nhất: **nhận ra `hoi_sau`** (2/4 tin lệch giữa người; 3/7 lỗi của model v1 là bỏ sót `hoi_sau`) và **`tu_hoi` ↔ `bam_nut`** với tin chép câu gợi ý (3/7 lỗi của model v1).

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | **1** | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | **3** | 0 | 0 | 1 | 0 | 0 |
| bam_nut | 0 | 0 | **5** | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | **3** | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 3 | 0 | **6** | 0 | 0 |
| hoi_sau | 1 | 1 | 0 | 0 | 1 | **3** | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | **2** |

Với prompt v2, hai ô thay đổi: hàng `hoi_sau` thành 1 / 0 / 0 / 0 / 0 / **5** / 0. Các hàng khác giữ nguyên.

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai |
|---|---|---|---|
| T00399 (stt 5) | `hoi_sau` | `tu_hoi` (v1) | **Định nghĩa mơ hồ.** Luật 3 bảo "sang ý khác là `tu_hoi`", model theo đúng chữ của luật. Cả ba người lại đọc câu mở đầu bằng "thế" sau một câu hỏi trước là đang đi tiếp mạch hỏi. Đã sửa ở v2 |
| T01301 (stt 20) | `hoi_sau` | `coc_loc` | **Bị độ dài lái.** Tin chỉ hai chữ ("phần pdf"), model coi là không có nội dung. Đọc cùng tin trước (xin giải thích bài học), đây là người học nói rõ phần muốn được giải thích. Luật 5 đã nói độ dài không quyết định, nhưng định nghĩa `coc_loc` ("một hai chữ") lại kéo ngược lại. v2 chưa sửa vì lỗi nằm ở nửa sau |
| T00421 (stt 29) | `ngoai_bai` | `tu_hoi` | **Luật mâu thuẫn với cách người đọc.** Luật 9 nói câu hỏi về lớp học là `tu_hoi`. Cả ba người gắn `ngoai_bai` vì "lớp có bao nhiêu người" hỏi cho vui ngay sau câu chào, không để học. Luật 9 cần thêm "về lớp học **để học**" |

**Ba tin T01544, T01075, T01068 (stt 24–26): model `bam_nut`, nhãn chốt `tu_hoi`.** Đây là lệch do **người thiếu ngữ cảnh**, không hẳn model sai. Ba câu này trùng nguyên văn câu gợi ý trên slide (từng xuất hiện sau tiền tố nút bôi đen), nên theo luật 10 là `bam_nut` (nghi chép). Model được cấp danh sách câu gợi ý, còn người gắn tay chỉ thấy phiếu nên không biết đó là câu chép. Nếu tính ba tin này là model đúng, khớp v2 lên 28/30. Bài học: **phiếu gắn tay cần có cột "trùng câu gợi ý"**, nếu không người và model đang chấm trên hai bộ thông tin khác nhau.

**Những tin model v1 tự đánh dấu là khó** (trước khi có nhãn tay), đối chiếu với nhãn chốt:

| Mã tin | Model v1 gắn | Nhãn chốt | Chỗ khó |
|---|---|---|---|
| T00399 | `tu_hoi` | `hoi_sau` ✗ | Có từ nối "thế", nhưng hỏi sang khái niệm khác tin trước |
| T02188 | `tu_hoi` | `tu_hoi` ✓ | Có dạng câu gợi ý trên slide, nhưng không trùng câu nào từng đi qua nút bôi đen |
| T01301 | `coc_loc` | `hoi_sau` ✗ | Hai chữ, nối tiếp tin xin giải thích bài |
| T00350 | `ngoai_bai` | `hoi_sau` ✗ | Câu hỏi bình thường, nhưng nối tiếp một tin thử chèn lệnh hệ thống |

Model đoán đúng chỗ mình yếu: 3/4 tin tự đánh dấu khó là 3 trong 4 lỗi không liên quan đến câu chép.

**Giới hạn của phép đo lại:** "model" v2 là cùng phiên Claude đã thấy nhãn chốt của cả 30 tin. Nhóm chỉ đưa vào v2 một luật rút từ lỗi nửa đầu (T00399), và áp luật đó một cách máy móc lên nửa sau (chỉ đổi T00350, cũng mở đầu bằng "thế"). Dù vậy, muốn đo sạch thì phải chạy prompt v2 trong một phiên mới chưa thấy nhãn. Với 15 tin, chênh 1 tin là 6,7 điểm, nên 60% → 66,7% chưa phải bằng chứng chắc rằng v2 tốt hơn. Mẫu 300 tin vẫn dùng nhãn v1.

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
