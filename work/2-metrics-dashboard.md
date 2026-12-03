# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

Script: [`scripts/01_filter_accounts.py`](scripts/01_filter_accounts.py) · Kết quả: [`clean/learners_flagged.csv`](clean/learners_flagged.csv) (cột `giu` = 1 là giữ).

**Bước 1 · Nhìn cột `nhom_lop` trong `01_learners.csv`.** Có 9 nhóm. Sáu nhóm trông như lớp học (`2A`, `2B`, `3A`, `3B`, `AI20K Level 2`, `AI20K Level 3-4`). Ba nhóm lạ: `dev` (5), `labcoach-k3` (21), `(không ghi)` (53).

**Bước 2 · Đếm hành vi từng nhóm** (số dấu vết ở file 02, 04, 05, 06, 07, 08):

| Nhóm | Tài khoản | Có dấu vết | Tin chat | Tin chat / người có dấu vết |
|---|---:|---:|---:|---:|
| `AI20K Level 3-4` | 721 | 487 | 1.585 | 3,3 |
| `3A` | 329 | 108 | 385 | 3,6 |
| `3B` | 328 | 61 | 77 | 1,3 |
| `AI20K Level 2` | 362 | 17 | 2 | 0,1 |
| `2A` / `2B` | 148 / 148 | 0 / 1 | 0 | – |
| **`dev`** | 5 | 3 | 134 | **44,7** |
| **`labcoach-k3`** | 21 | 0 | 0 | – |
| **`(không ghi)`** | 53 | 9 | 30 | 3,3 |

**Bước 3 · Quyết định từng nhóm lạ:**

| Nhóm | Quyết định | Bằng chứng |
|---|---|---|
| `dev` (5) | **Bỏ** | Tên nhóm là tài khoản đội kỹ thuật. Hai tài khoản nhắn 81 và 53 tin, đứng **số 1 và số 4** toàn bộ data; trung bình 44,7 tin/người, gấp hơn 10 lần lớp thật. Nội dung kiểu **thử hệ thống**: gửi "hi" liên tục 5 lần trong 5 giây (T00584–T00588), hỏi bot có nhớ mình không (T00458, T00462, T00502), hỏi bạn học AI xuất hiện theo tần suất nào (T00456–T00457), gửi tiếng Trung để thử (T00080–T00082). |
| `labcoach-k3` (21) | **Bỏ** | Tên nhóm là coach/trợ giảng, không phải người học. Không có dấu vết nào, nên chỉ ảnh hưởng **mẫu số** "tổng tài khoản". |
| `(không ghi)` (53) | **Bỏ** (ngã rẽ, xem N1) | Không thuộc lớp nào. 47 tài khoản tạo lẻ ngày 15/09 (ngoài hai đợt nhập lớp 10/09 và 05/11), gần như không dùng. Các tài khoản còn lại tạo lẻ đúng ngày dùng và chỉ hoạt động 1–2 ngày: một tài khoản tạo **17/11, đúng ngày Sổ hiểu bài ra mắt**, dùng sổ ngay hôm đó; hai tài khoản tạo 26/11 và 29/11 cũng chỉ dùng trong một buổi. Đây là dấu hiệu tài khoản **UAT** kiểm thử phát hành. Hai tài khoản tạo 13/10 hỏi kiểu dò sản phẩm, lặp một câu 3 lần (T00515, T00523, T00528–T00531). |

**Bước 4 · Những trường hợp đã xét nhưng GIỮ lại:**
- **Người học thật thử tiêm lệnh** (đòi in system prompt, bảo "bỏ qua mọi hướng dẫn"): T00027, T00131, T00158, T00326, T00444, T01977. Họ thuộc lớp thật (`3A`, `3B`, `AI20K Level 3-4`), và khoá học có dạy prompt injection. Đây là **hành vi người học**, nên giữ tài khoản. Các tin này sẽ gắn nhãn `ngoai_bai` ở Chặng 3.
- **Lớp gần như không hoạt động** (`2A` 0/148, `2B` 1/148, `AI20K Level 2` 17/362): giữ, vì đây là người học thật chưa dùng app. Họ bị loại khỏi mẫu số "người hoạt động" ở N2, không phải ở bước này.

**Bước 5 · Số đổi bao nhiêu** (chạy script, ba phương án):

| Số chính | C. Không lọc | B. Bỏ `dev` + `labcoach` | **A. Bỏ cả `(không ghi)` (chọn)** |
|---|---:|---:|---:|
| Tổng tài khoản | 2.115 | 2.089 | **2.036** |
| Tài khoản có dấu vết | 686 | 683 | **674** |
| % có dấu vết / tổng tài khoản | 32,4% | 32,7% | **33,1%** |
| Tổng tin chat với AI | 2.213 | 2.079 | **2.049** (−7,4%) |
| Người nhắn AI ≥ 1 tin | 299 | 297 | **291** |
| % nhắn AI / người có dấu vết | 43,6% | 43,5% | **43,2%** |
| Tin TB / người nhắn AI | 7,40 | 7,00 | **7,04** |
| Tin tự viết TB / người nhắn AI (bỏ tin bấm nút) | 5,60 | 5,23 | **5,23** |
| Người mở Sổ hiểu bài | 116 | 115 | **113** |
| Người viết ≥ 1 ý trong sổ | 28 | 27 | **25** (−11%) |
| Người nhắn nhiều nhất (số tin) | 81 (là `dev`) | 72 | **72** |

**Đọc số:** các tỷ lệ trên người hoạt động gần như không đổi (dưới 0,5 điểm %). Thay đổi lớn nằm ở **số đếm tuyệt đối** và **các nhóm nhỏ**:
- tổng tin chat giảm 7,4%;
- trung bình tin/người giảm 5%;
- số người viết sổ giảm 11%;
- nếu không lọc, "người dùng AI tích cực nhất" là một tài khoản `dev`.

Chặng 4 (pro user) và Sổ hiểu bài (chỉ 25–28 người) **bắt buộc** phải lọc.

> ⚠️ Cách nhận tin bấm nút ở trên đang dùng tạm luật "câu bắt đầu bằng hai mẫu do app tự điền" (xem mô tả file 05). Luật chính thức sẽ chốt ở Chặng 3 (nhãn `bam_nut`).

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev` + `labcoach-k3` + `(không ghi)` (79 tài khoản) | 674 người hoạt động · 2.049 tin chat · 25 người viết sổ | Chỉ bỏ `dev` + `labcoach-k3`, giữ `(không ghi)` | 683 người hoạt động · 2.079 tin chat · 27 người viết sổ | `(không ghi)` không thuộc lớp nào, tạo lẻ ngoài đợt nhập lớp, hoạt động 1–2 ngày trùng mốc phát hành (17/11, Sổ hiểu bài): giống UAT. Bỏ nhầm thì mất 9 người (1,3%); giữ nhầm thì làm bẩn nhóm Sổ hiểu bài (2/27 = 7%). Không lọc: 686 · 2.213 · 28 |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
