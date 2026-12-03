# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

Mọi metric tính trên người học đã lọc ở N1, khoảng 07/10–30/11 (N2), trừ khi ghi khác. Script: [`scripts/04_metrics.py`](scripts/04_metrics.py), số lưu ở [`clean/metrics.json`](clean/metrics.json).

**Hai luật nền dùng ở nhiều metric:**
- **Xem hết video:** cặp người × video có các đoạn đã phát, gộp đoạn trùng, phủ ≥ 90% độ dài (N3).
- **Tin tự viết:** tin trong file 05 **không** bắt đầu bằng hai câu do app tự điền ("giải thích giúp mình đoạn này trong bài giảng:", "Vì sao mình chọn sai câu này?").

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Activation 7 ngày** | % người học **xem hết ≥ 1 video** trong 7 ngày kể từ **ngày có dấu vết đầu tiên**. Mẫu: người có ngày đầu ≤ 23/11, để đủ 7 ngày quan sát | 04 `cac_doan_da_xem`, 03 `do_dai_giay`; ngày đầu từ 02, 04, 05, 07, 08 `thoi_diem_vn` | Outcome (gần) | Lần đầu nhận đủ một bài giảng. "Mở video" không phân biệt được ai: 98,7% người mở video trong 7 ngày đầu. Mốc là ngày có dấu vết đầu, vì ngày tạo tài khoản là ngày nhập lớp hàng loạt |
| 2 | **North Star · Người có buổi học chủ động mỗi tuần** | Số (và %) người hoạt động trong tuần có ít nhất một **ngày học N** mà trong cùng tuần họ vừa **xem hết ≥ 1 video của ngày N**, vừa **tự tạo ý về ngày N** (tin tự viết cho trợ giảng hoặc bạn học AI, không tính tin bấm nút hay chép câu gợi ý; hoặc viết ý trong Sổ hiểu bài) | 04 + 03 (xem hết, `ngay_hoc`); 05 `cau_hoc_vien_viet`, `ngay_hoc`; 07 `ngay_hoc` | Outcome (gần nhất với "hiểu bài" mà log cho phép) | Ghép **nhận bài** (xem hết) với **xử lý bài** (tự nói, tự hỏi). Khó "gian": tăng số tin bấm nút hay mở video không làm tăng chỉ số này |
| 3 | **Engagement · Video xem hết / người hoạt động** | Tổng cặp xem hết / số người hoạt động; kèm trung vị | 04, 03 | Output | Độ sâu của tính năng video. Trung bình cao có thể do vài người xem rất nhiều, nên đi kèm trung vị |
| 4 | **Retention tuần** | Đủ 6 thành phần, xem bên dưới | 02, 04, 05, 07, 08 `thoi_diem_vn` | Outcome (thói quen) | Nhịp của Preclass là tuần học (Chặng 1) |
| 5 | **Trợ giảng AI · % người tự viết cho AI** | Người có ≥ 1 tin tự viết / người hoạt động. Ghi kèm tỷ lệ tin bấm nút trên tổng tin | 05 `cau_hoc_vien_viet`, `ma_hv`, `thoi_diem_vn` | Output | Tách người thật sự mở lời với người chỉ bấm nút. Mức sâu của tin đo ở Chặng 3 (nhãn A) |
| 6 | **Sổ hiểu bài · % viết ý, % viết lại sau nhận xét** | Người viết ≥ 1 ý / người hoạt động từ 17/11 thuộc lớp `AI20K Level 3-4` (N4). Viết lại = nhờ nhận xét ≥ 2 lần cho cùng một ý | 07 `ma_hv`, `so_lan_nho_nhan_xet`; 08 `su_kien` | Viết: output · **Viết lại sau nhận xét: outcome** | Viết lại sau khi Snoop chỉ chỗ sai là dấu hiệu người học **tự sửa hiểu biết**, đúng giá trị tính năng hứa hẹn |
| 7 | **Canh chừng · Hỏi lại cùng câu** | % tin đang làm bài có `lan_hoi_thu_ve_cung_cau` ≥ 2 | 05 `lan_hoi_thu_ve_cung_cau` | Canh chừng | Nếu đẩy "dùng AI" lên mà AI trả lời không trúng, người học sẽ hỏi lại nhiều lần |
| 8 | **Canh chừng · Xem hết giả** | % cặp có `video_ended` nhưng phủ < 90% (tua tới cuối) | 04 `su_kien`, `cac_doan_da_xem` | Canh chừng | Nếu đội được thưởng theo "xem hết", cách rẻ nhất là làm người học tua nhanh. Kèm độ trễ AI p90 (05 `do_tre_ms`) làm chỉ số chất lượng |

**Activation:**
- **Sự kiện bắt đầu:** ngày có dấu vết người học đầu tiên (từ 07/10).
- **Sự kiện activation:** xem hết ≥ 1 video (phủ ≥ 90%).
- **Khung thời gian:** 7 ngày.
- **Kết quả:** **160/533 = 30,0%**. Nếu dùng "mở video lần đầu" thì là 98,7%, không phân biệt được ai.

**Retention (6 thành phần):**
1. **Ai:** người học sau N1, có dấu vết người học từ 07/10 (588 người). Báo cáo chính cho cohort lớn nhất (tuần 09/11, 352 người).
2. **Mốc bắt đầu:** tuần có dấu vết đầu tiên của người đó, không phải ngày tạo tài khoản.
3. **Hành vi tính là quay lại:** có ≥ 1 ngày có dấu vết do người học tạo (phiên app, video, chat, sổ) trong tuần đó (N5: đếm ngày, không đếm phiên).
4. **Nhịp:** tuần học (thứ Hai – Chủ nhật).
5. **Kỳ đo:** tuần 1 và tuần 2 sau tuần bắt đầu. Tuần 3 của cohort 09/11 chỉ có 1 ngày data, không dùng.
6. **Mẫu số:** toàn bộ người trong cohort (người có dấu vết ở tuần 0).
- **Kết quả cohort 09/11:** tuần 1 = **43,5%**, tuần 2 = **40,3%**.

**North Star:** người có buổi học chủ động mỗi tuần (metric 2):
- tuần 09/11: 47/402 = 11,7%;
- tuần 16/11: 38/203 = 18,7%;
- tuần 23/11: 20/245 = 8,2%.

> **Cập nhật sau Chặng 3:** luật "tin tự viết" nay bỏ thêm **129 tin chép nguyên câu gợi ý trên slide** (nhãn `bam_nut`, luật 10). Số tin bấm nút từ 07/10 tăng từ 526 lên 655 (40,0% tin). Người tự viết cho AI giảm từ 175 xuống 168 (28,6% người hoạt động). North Star trước khi sửa là 49 · 43 · 22 người mỗi tuần.

**Chỉ báo sớm:** % người **tự viết ≥ 1 tin** trong tuần đầu tiên. Người làm vậy quay lại tuần sau nhiều hơn (giả thuyết 1).

**Chỉ số canh chừng:**
- hỏi lại cùng câu: **11,9%** (mẫu 219 tin có ghi lần hỏi);
- xem hết giả: **97/1.977 = 4,9%** cặp có `video_ended`;
- độ trễ AI: p50 2,4 giây, p90 4,7 giây.

## Ba giả thuyết
1. **H1 · Chủ động với AI → quay lại:** người học **tự viết ≥ 1 tin** cho AI trong tuần đầu thì **quay lại tuần sau** nhiều hơn người không tự viết, vì việc tự đặt câu hỏi cho thấy họ đang thật sự xử lý bài chứ không chỉ mở app.
2. **H2 · Viết sổ → học tiếp nhiều hơn:** người học **viết ý trong Sổ hiểu bài** thì **xem hết nhiều video hơn** sau 17/11 so với người chỉ mở sổ hoặc không mở, vì viết lại bằng lời mình giúp họ thấy chỗ chưa hiểu và quay lại bài giảng.
3. **H3 · Chỗ hỏi AI là chỗ khó:** tin tự viết cho AI **dồn vào cùng đoạn video** nơi người học **bỏ dở nhiều nhất**, vì đó là đoạn khó; trợ giảng AI đang (hoặc nên) đỡ đúng chỗ đó.

Kết quả kiểm: xem mục "Ba insight" ở cuối file.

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
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có ≥1 dấu vết do người học tạo (02, 04, 05, 07, 08) trong **07/10–30/11**, khoảng mọi file chính đều có ghi | **588** người hoạt động · % dùng trợ giảng AI = 205/588 = **34,9%** | Có dấu vết ở bất kỳ file nào, toàn bộ 10/09–30/11 | **674** người · % dùng trợ giảng AI = 291/674 = **43,2%** | Phương án bỏ lấy chat từ 16/09 nhưng video mới ghi từ 06/10 và phiên app từ 25/09. Một người chat tháng 9 được tính "hoạt động" vì chat, nhưng không thể có video ở kỳ đó, nên mọi tỷ lệ chéo tính năng bị lệch. Ghép sai (chat mọi lúc / hoạt động từ 07/10) ra 49,5%. Cái giá: mất 86 người chỉ dùng trước 07/10 |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Đơn vị **cặp người × video**; xem hết = các đoạn đã phát, **gộp đoạn trùng**, phủ **≥ 90%** độ dài video | 2.032/4.931 cặp = **41,2%** | (a) có sự kiện `video_ended`; (b) cộng thẳng các đoạn (tính trùng) ≥ 90%; (c) đơn vị là lượt mở | (a) **40,1%** · (b) **42,4%** · (c) **22,3%** lượt | `video_ended` sinh ra được bằng cách **tua tới cuối**: 61 cặp có `ended` mà chỉ phủ dưới 50%, trong đó 55 cặp có tua. Cộng thẳng thì 948 cặp (19%) vượt 100%, cao nhất 780%. Tính theo lượt mở thì phạt người xem nối nhiều lần |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Người dùng = **viết ≥ 1 ý** (file 07). Mẫu số = **người hoạt động từ 17/11 thuộc lớp `AI20K Level 3-4`** (lớp duy nhất có sổ) | 25/308 = **8,1%** | Người dùng = mở tab sổ; mẫu số = toàn bộ người hoạt động A | mở sổ: 113/588 = **19,2%**. Ghép khác: viết/588 = 4,3%; viết/tổng tài khoản = 1,2%; mở/308 = 36,7% | Mở tab không chứng minh dùng: 88/113 người mở mà không viết ý nào. Sổ ra mắt 17/11 và chỉ lớp `AI20K Level 3-4` thấy, nên chia cho người hoạt động từ tháng 10 hay lớp khác là phạt tính năng vì người chưa từng được thấy nó |
| N5 | Thế nào là quay lại | Đếm **số ngày có hoạt động** (≥ 1 dấu vết người học/ngày); quay lại = có hoạt động ở **tuần học** k ≥ 1 sau tuần đầu | ≥ 2 ngày: 398/588 = **67,7%** · cohort 09/11 quay lại tuần 1: **43,5%** | Đếm số phiên (`session_started`) | ≥ 2 phiên: 326/588 = **55,4%** · cohort 09/11 tuần 1: **25,3%** | Phiên app không phản ánh việc quay lại: 94 người có ≥ 2 ngày hoạt động nhưng chỉ ≤ 1 phiên (nhiều khả năng app giữ phiên cũ, quay lại không sinh `session_started`; data không xác nhận); 22 người có ≥ 2 phiên trong cùng một ngày; 16 người có hoạt động mà 0 phiên |

### Chi tiết N4 · Ai là người dùng Sổ hiểu bài

Script: [`scripts/03_n4_n5_rhythm.py`](scripts/03_n4_n5_rhythm.py)

**Phát hiện:** cả **113/113** người mở sổ đều thuộc lớp `AI20K Level 3-4`. Không người nào ở `3A`, `3B`, `AI20K Level 2` có dấu vết sổ. Tính năng có thể chỉ được bật cho lớp này, hoặc chỉ lớp này còn học sau 17/11. Data không cho phân biệt hai khả năng.

| Mẫu số | n | Mở sổ | Viết ≥ 1 ý | Viết lại sau nhận xét (nhờ nhận xét ≥ 2 lần) |
|---|---:|---:|---:|---:|
| Tổng tài khoản (sau N1) | 2.036 | 113 (5,6%) | 25 (1,2%) | 16 (0,8%) |
| Người hoạt động A (07/10–30/11) | 588 | 113 (19,2%) | 25 (4,3%) | 16 (2,7%) |
| Người hoạt động từ 17/11 | 314 | 113 (36,0%) | 25 (8,0%) | 16 (5,1%) |
| **Người hoạt động từ 17/11, lớp `AI20K Level 3-4` (chọn)** | **308** | **113 (36,7%)** | **25 (8,1%)** | **16 (5,2%)** |

Cùng tử số 25 người viết, tỷ lệ chạy từ **1,2% đến 8,1%** (gấp gần 7 lần) chỉ do đổi mẫu số. Dashboard ghi **phễu**: 308 thấy được sổ → 113 mở (36,7%) → 25 viết (22% người mở) → 16 viết lại sau nhận xét (64% người viết). Chỗ rơi lớn nhất là **từ mở sang viết**.

### Chi tiết N5 · Thế nào là quay lại

**Nhịp (từ Chặng 1):**
- Nội dung ngày học N được mở chủ yếu trong 1–2 ngày sau lần mở sớm nhất (ví dụ ngày 6: sớm nhất 12/11, trung vị 13/11).
- Người học hoạt động nhiều nhất vào T2 (437 người × ngày) và giảm dần tới CN (179).
- Khoảng cách giữa hai ngày hoạt động liên tiếp có trung vị 1 ngày. 88% khoảng cách ≤ 7 ngày.

Vì vậy nhịp đo là **tuần học**: không phải ai cũng vào mỗi ngày, nhưng người đang học thì vào ít nhất một lần mỗi tuần.

| Cách đếm | ≥ 2 lần / 588 | Cohort tuần 09/11 (n = 352) quay lại tuần 1 |
|---|---:|---:|
| **Ngày có hoạt động (chọn)** | 398 (67,7%) | 153 (43,5%) |
| Phiên app (`session_started`) | 326 (55,4%) | 89 (25,3%) |

Đếm phiên cho số **thấp hơn 18 điểm %**. Giả thuyết: phiên được giữ khi người học quay lại, nên nhiều lần quay lại không sinh `session_started` (cần đội kỹ thuật xác nhận). Câu hỏi gợi mở "mở app một lần rồi để tab cả tuần" cũng thuộc dạng này: một phiên, nhiều ngày học.

Đã kiểm thêm: không có lượt mở video nào có dấu vết kéo dài quá 24 giờ. Nghĩa là trình phát không ghi tiếp khi tab bị bỏ quên qua đêm, nên đếm theo ngày có dấu vết không bị thổi phồng bởi tab treo.

**Retention tuần đầy đủ** (≥ 1 ngày hoạt động trong tuần k; cohort = tuần có dấu vết đầu tiên; [`clean/retention_weekly.csv`](clean/retention_weekly.csv)):

| Cohort (tuần bắt đầu) | n | Tuần 1 | Tuần 2 | Tuần 3 |
|---|---:|---:|---:|---:|
| 12/10 (lớp `3A`, `3B`) | 72 | 15,3% | 5,6% | 4,2% |
| 02/11 | 71 | 70,4% | 36,6% | 46,5% |
| **09/11 (lớp `AI20K Level 3-4` chính)** | **352** | **43,5%** | **40,3%** | 15,9%* |
| 16/11 | 24 | 50,0% | 16,7% | – |
| 23/11 | 56 | 19,6% | – | – |

\* Tuần 3 của cohort 09/11 là 30/11, chỉ có **1 ngày** data, nên chưa đủ kỳ. Không đọc như sụt giảm thật.

### Chi tiết N2 · Ai là người hoạt động, trong khoảng nào

Script: [`scripts/02_n2_n3.py`](scripts/02_n2_n3.py) · Kết quả: [`clean/active_learners.csv`](clean/active_learners.csv). Mọi số dưới đây đã qua bộ lọc N1 (2.036 tài khoản).

**Ngày bắt đầu ghi thật của từng file** (đo từ data, khớp mô tả):

| File | Ghi từ |
|---|---|
| 05 chat | 16/09 |
| 02 phiên app | 25/09 |
| 04 video | 06/10 |
| 06 bạn học AI | 07/10 |
| 08 Sổ hiểu bài | 17/11 (ngày ra mắt tính năng, không phải lỗ hổng ghi) |

**Luật chọn:**
- **Hoạt động** = có ít nhất một dấu vết do **người học chủ động tạo** (02, 04, 05, 07, 08) trong khoảng **07/10–30/11**.
- **Không tính 06:** lời bạn học AI do hệ thống tự sinh khi video đang chạy, không phải hành động của người học. Kiểm lại thì không ai chỉ có dấu vết 06 mà không có gì khác, nên bỏ 06 không làm đổi số.

| Phương án | Người hoạt động | % dùng trợ giảng AI (có ≥1 tin chat) |
|---|---:|---:|
| **A. Dấu vết người học, 07/10–30/11 (chọn)** | **588** | 205 / 588 = **34,9%** |
| B. Bất kỳ file nào, 10/09–30/11 | 674 | 291 / 674 = 43,2% |
| ❌ Ghép lệch kỳ: chat mọi lúc / hoạt động 07/10+ | – | 291 / 588 = 49,5% |
| ❌ Chỉ tính người có phiên app (02), chat mọi lúc | 601 | 218 / 601 = 36,3% |

**Phát hiện khi trả lời câu "người chỉ có chat mà không có phiên app thì sao?":**
- Có **73/291 người chat** không có phiên app nào.
- Cả 73 người đều chat **trước 25/09**, ngày file 02 bắt đầu ghi; chỉ 1 tin rơi vào 27/09.
- Đây là **lỗ hổng ghi log**, không phải hành vi lạ.
- Trong khoảng 07/10–30/11, **mọi người** có dấu vết ở 04, 05, 07, 08 đều có phiên app. Tập "có phiên app" (588) trùng hoàn toàn tập A.
- Vì vậy trong khoảng chung, "hoạt động" theo phiên app hay theo mọi file đều ra cùng một kết quả. Khoảng thời gian mới là chỗ quyết định.

**Vì sao chọn A dù mất 86 người:** mọi tỷ lệ chéo tính năng (dùng AI / hoạt động, xem hết / hoạt động) cần tử số và mẫu số **cùng kỳ**. Kỳ 16/09–06/10 không có dữ liệu video, nên ở kỳ đó một người "hoạt động" chỉ có thể là người chat, và tỷ lệ dùng AI bị đẩy lên. Nếu cần nói về người dùng từ tháng 9 (lớp `3A`, `3B` tạo tài khoản từ 10/09), ghi riêng: "674 người từng có dấu vết, trong đó 86 người chỉ hoạt động trước 07/10".

### Chi tiết N3 · Thế nào là xem hết

Script: [`scripts/02_n2_n3.py`](scripts/02_n2_n3.py) · Kết quả: [`clean/video_pairs.csv`](clean/video_pairs.csv)

**Bước 1 · Một lượt xem là gì.** Có 9.628 lượt mở (`video_opened`), gộp thành 4.931 cặp người × video (bỏ 31 cặp thuộc video không có độ dài ở file 03). Chọn **cặp**: người học thường mở một video nhiều lần để xem nối, và câu hỏi của sếp là "người học có xem hết bài không", không phải "mỗi lần bấm mở có xem hết không".
- Tính theo lượt mở: 22,3% lượt phủ ≥ 90%.
- Tính theo cặp: 41,2%.
- Tính theo lượt thì người xem nối hai lần bị đếm thành hai lượt "bỏ dở".

**Bước 2 · Dùng sự kiện hay dùng phần đã phát.**

| Luật | Cặp xem hết | % |
|---|---:|---:|
| R1 · có `video_ended` | 1.977 | 40,1% |
| **R2 · phủ không trùng ≥ 90% (chọn)** | **2.032** | **41,2%** |
| R2b · phủ không trùng ≥ 80% | 2.095 | 42,5% |
| R2c · phủ không trùng ≥ 95% | 1.955 | 39,6% |
| R3 · cộng thẳng (tính trùng) ≥ 90% | 2.090 | 42,4% |

Hai luật R1 và R2 ra số gần nhau, nhưng **không cùng tập cặp**:
- **97 cặp có `video_ended` nhưng phủ < 90%.** 61 cặp phủ dưới 50%, và 55/61 cặp có tua. Đọc log: người học tua liên tiếp vài bước (mỗi bước nhảy 20–80 giây) rồi để chạy đoạn cuối, hoặc tua thẳng tới ≥ 90% độ dài (28 cặp). Trình phát vẫn bắn `video_ended`. **Đây là cách sinh ra "xem tới cuối" mà không xem hết.**
- **152 cặp phủ ≥ 90% nhưng không có `video_ended`:** dừng trước giây cuối, hoặc rời trang ngay trước khi hết.

**Bước 3 · Đoạn trùng.**
- Cộng thẳng: **948 cặp (19,2%) vượt 100%** độ dài video, cao nhất **780%**. Đây là người tua lại xem nhiều lần.
- Gộp đoạn trùng: cao nhất đúng 100%.
- R2 đo "**đã xem bao nhiêu phần** của video". Số giây phát cộng thẳng (R3) chỉ dùng cho câu "**xem lại** nhiều không", không dùng cho "xem hết".

**Vì sao ngưỡng 90%:**
- Từ 80% lên 95% số chỉ đổi 2,9 điểm (42,5% → 39,6%), nên kết luận không nhạy với ngưỡng.
- 90% chừa chỗ cho phần cuối video thường là lời chào hoặc màn kết, và cho việc trình phát gửi đoạn cuối lệch vài giây.

**Một mẫu số khác cần nói rõ:**
- 1.996/4.931 cặp (40%) **mở video nhưng không phát giây nào**: mở rồi rời, hoặc trình phát chưa kịp gửi đoạn.
- Nếu mẫu số chỉ gồm cặp đã phát ≥ 1 giây thì tỷ lệ xem hết là 2.032/2.935 = **69,2%**.
- Dashboard dùng **41,2% (mọi cặp đã mở)** và ghi chú con số 69,2%.

**Theo người học:** trong 584 người có mở video (sau N1, video có độ dài), **196 người (33,6%)** xem hết ít nhất 1 video theo R2. Theo R1 là 210 người (36,0%). R1 cao hơn 14 người, phù hợp với việc `video_ended` tính cả những cặp chỉ tua tới cuối.

## Kiểm tay 10 cặp người × video (Bước 4)

Mẫu: 10 cặp chọn ngẫu nhiên (`seed = 20`) trong 4.931 cặp, gồm:
- [`clean/handcheck_sample.csv`](clean/handcheck_sample.csv): kết luận của luật R2. Cột `ket_luan_tay`, `khop` để trống, nhóm điền.
- [`clean/handcheck_events.csv`](clean/handcheck_events.csv): 58 dòng dấu vết của 10 cặp đó, để đọc tay.

Nhóm đọc từng dòng dấu vết của 10 cặp (bản đã giấu kết quả của luật), tự cộng đoạn đã phát (đoạn xem lại chỉ tính một lần) và kết luận "xem hết" khi phủ ≥ 90% độ dài.

**Khớp 10 / 10** với luật R2. Không có trường hợp lệch.

| Kết luận tay | Số cặp | Ghi chú |
|---|---:|---|
| Xem hết | 6 | 2 cặp nếu cộng thẳng các đoạn sẽ ra trên 100% (129%, 143%): phải gộp đoạn xem lại |
| Chưa xem hết | 4 | Cả 4 chỉ có `video_opened`, không phát giây nào |

**Điều kiểm tay cho thấy:**
- **Cặp khó nhất là HVFAD227.** Lần 1 tua bỏ hai đoạn nhưng vẫn có `video_ended`. Lần 2, hai ngày sau, phát lại 82.7–190.9 và bù được một đoạn. Gộp lại phủ 178.1/190.9 = 93,3%, vừa qua ngưỡng 90%. Nếu chỉ nhìn lần 1, kết luận sẽ phụ thuộc vào việc tính theo lượt mở hay theo cặp (ngã rẽ N3).
- **Giới hạn của mẫu:** 4/10 cặp là mở mà không phát, quá dễ phán. Mẫu không có cặp nào có `video_ended` nhờ tua tới cuối (61 cặp trong 4.931), nên 10/10 chưa kiểm được đúng chỗ luật R2 khác luật dựa vào `video_ended`.
- **"Đã phát" không phải "đã nhìn":** ở HVEB835D, nhiều đoạn được phát khi người học đã chuyển tab (`hidden`). Luật R2 vẫn tính là xem.

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"

- **Câu trả lời của AI (Gemini, đã tắt Gemini Apps Activity để không dùng dữ liệu huấn luyện; dán nguyên):**

  > Áp dụng quy tắc xem hết = tổng thời lượng các đoạn đã phát không trùng lặp ≥90% độ dài video (đối chiếu từ 04_video_events.csv, 03_videos.csv và 01_learners.csv), kết quả cụ thể theo từng góc nhìn như sau:
  >
  > 1. Tính theo cấp độ Người học (ma_hv)
  > Trên tổng số người học có mở video (594 học viên): Có 199 / 594 người học xem hết ít nhất 1 video, chiếm 33,50%.
  >
  > Trên tổng số học viên toàn hệ thống (2.115 học viên): Có 199 / 2.115 người học xem hết ít nhất 1 video, chiếm 9,41%.
  >
  > Xem hết toàn bộ các video đã mở: Chỉ có 3 / 594 học viên có mở video (0,51%, tương đương 0,14% toàn hệ thống) hoàn thành ≥90% tất cả các video mà họ từng mở.
  >
  > Tỷ lệ hoàn thành trung bình của mỗi học viên có mở video: Trung bình mỗi người xem hết 16,57% số video họ đã mở (tương đương 3,43 video/người, trung vị là 0 video).
  >
  > 2. Tính theo cấp độ Lượt xem (cặp người học × video)
  > Nếu tính trên tổng số lượt mở học từng video riêng biệt:
  >
  > | Chỉ số đo lường | Số lượng | Tỷ lệ (%) |
  > |---|---|---|
  > | Tổng số cặp người học × video đã mở | 5.063 | 100,00% |
  > | Số cặp đạt mức xem hết (≥90% thời lượng) | 2.040 | 40,29% |
  > | Số cặp chưa xem hết (<90% thời lượng) | 3.023 | 59,71% |
  >
  > (Ghi chú: Nếu chỉ dựa vào sự kiện video_ended thay vì tính gộp đoạn phát ≥90%, số cặp ghi nhận kết thúc là 2.001 / 5.063, tương đương 39,52%).

- **Số của chúng tôi:** **41,2%** cặp người × video xem hết (2.032/4.931), luật R2: phần đã phát gộp đoạn xem lại phủ ≥ 90%, sau khi lọc tài khoản (N1). Theo người: 196/584 = 33,6% người có mở video đã xem hết ít nhất 1 video.

- **Khác ở đâu, vì sao:**

  | | AI | Nhóm | Vì sao khác |
  |---|---|---|---|
  | Cặp người × video | 5.063 | 4.931 | AI **không lọc tài khoản**: 101 cặp thuộc 10 tài khoản `dev` và `(không ghi)` (UAT) vẫn nằm trong mẫu số |
  | Người có mở video | 594 | 584 | Cùng lý do: 10 tài khoản test |
  | % cặp xem hết | 40,3% | 41,2% | Tài khoản test mở nhiều nhưng ít xem hết, nên kéo tỷ lệ xuống |
  | % người xem hết ≥ 1 video | 33,5% | 33,6% | Gần như trùng |
  | Mẫu số "toàn hệ thống" | 2.115 → 9,4% | (không dùng) | 2.115 gồm cả tài khoản test và người chưa từng mở app. 9,4% trộn "không xem hết" với "không vào", nên không dùng được |

  **Bên nào đúng hơn, theo tiêu chí nào:**
  - **Luật đo:** nhóm hỏi nguyên câu, không đưa quy tắc. AI **tự chọn** luật gộp đoạn không trùng ≥ 90%, giống luật R2 của nhóm, nên số gần nhau. Đây là điểm AI làm tốt.
  - **Lọc tài khoản (tiêu chí 1):** AI không lọc. Ở metric này lệch chỉ khoảng 1 điểm vì tài khoản test ít. Nhưng ở metric chat, tài khoản `dev` và `labcoach-k3` gửi rất nhiều tin, nên bỏ lọc sẽ lệch nặng hơn.
  - **Chọn một con số (tiêu chí 2):** AI đưa 6 con số với 3 mẫu số khác nhau (594, 2.115, 5.063) và không nói nên dùng số nào. Câu hỏi "bao nhiêu % người học xem hết video" chưa có câu trả lời. Nhóm chọn đơn vị cặp người × video vì đây là đơn vị của core action "xem hết một video" (ngã rẽ N3).
  - **`video_ended` (tiêu chí 3):** AI ghi rằng `video_ended` cho 39,5%, gần với 40,3%, nên dễ khiến người đọc nghĩ hai cách đo tương đương. Hai tổng gần nhau nhưng tập cặp khác nhau: 97 cặp có `video_ended` mà phủ dưới 90% (61 cặp phủ dưới 50%, phần lớn do tua tới cuối), bù lại là 152 cặp phủ ≥ 90% mà không có `video_ended`. Tổng 249 cặp bị xếp sai (5%) nhưng hai sai số triệt tiêu nhau. AI không chỉ ra chỗ này.
  - **Kết luận:** số của nhóm đúng hơn vì đã lọc tài khoản, chọn một đơn vị kèm lý do và đã kiểm tay (khớp 10/10). Phần AI làm đúng là tự nghĩ ra việc gộp đoạn xem lại.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"

- **Câu trả lời của AI (Gemini, dán nguyên, cùng phiên, cùng 4 file):**

  ```python
  import pandas as pd

  learners = pd.read_csv('01_learners.csv')
  events = pd.read_csv('04_video_events.csv')
  chat = pd.read_csv('05_tutor_chat.csv')

  all_users = set(learners['ma_hv'])
  video_users = set(events['ma_hv'])
  chat_users = set(chat['ma_hv'])
  active_users = video_users | chat_users

  print("Total learners:", len(all_users))
  print("Chat users:", len(chat_users))
  print("Pct of total learners:", round(len(chat_users)/len(all_users)*100, 2))
  print("Pct of active learners (video or chat):", round(len(chat_users)/len(active_users)*100, 2))
  print("Pct of video learners:", round(len(chat_users & video_users)/len(video_users)*100, 2))
  print("Total messages:", len(chat))
  print("Avg messages per chat user:", round(len(chat)/len(chat_users), 2))
  print("Median messages per chat user:", chat.groupby('ma_hv').size().median())
  print("Top agent:", chat['agent_tra_loi'].value_counts().head(2).to_dict())
  ```

  ```text
  Total learners: 2115
  Chat users: 299
  Pct of total learners: 14.14
  Pct of active learners (video or chat): 44.43
  Pct of video learners: 37.04
  Total messages: 2213
  Avg messages per chat user: 7.4
  Median messages per chat user: 3.0
  Top agent: {'Trợ giảng Snoop': 2009, 'Ducky Hay Hỏi': 85}
  ```

  > Từ dữ liệu của 2.213 lượt tương tác do **299 học viên** duy nhất thực hiện trong `05_tutor_chat.csv` (đối chiếu với danh sách 2.115 học viên trong `01_learners.csv` và 594 học viên xem video trong `04_video_events.csv`), tỷ lệ người học sử dụng trợ giảng AI theo từng mẫu số cụ thể là:
  >
  > * **Trên tổng số học viên toàn hệ thống (2.115 học viên):** Có **299 / 2.115** học viên sử dụng trợ giảng AI, đạt **14,14%**.
  > * **Trên nhóm học viên có hoạt động học tập (673 học viên từng mở video hoặc nhắn tin):** Có **299 / 673** học viên dùng trợ giảng AI, đạt **44,43%**.
  > * **Trên nhóm học viên có mở video bài giảng (594 học viên):** Có **220 / 594** học viên dùng trợ giảng AI, đạt **37,04%** *(79 học viên còn lại chỉ tương tác với trợ giảng AI mà chưa ghi nhận sự kiện mở video)*.
  >
  > ### Tổng quan mức độ sử dụng trợ giảng AI (nhóm 299 học viên)
  >
  > | Chỉ số | Giá trị |
  > | --- | --- |
  > | **Tổng số tin nhắn (`ma_tin`)** | 2.213 tin |
  > | **Trung bình / Trung vị số tin mỗi học viên** | 7,40 tin / 3,0 tin |
  > | **Agent phản hồi chính** | Trợ giảng Snoop (2.009 tin — 90,78%) |
  > | **Kênh tương tác phổ biến nhất** | `video_question` (1.977 tin — 89,34%) |

- **Số của chúng tôi:** **28,6%** người hoạt động (168/588) **tự viết** ít nhất một tin cho AI từ 07/10 đến 30/11 (không tính tin bấm nút và tin chép câu gợi ý). Nếu tính mọi tin, kể cả bấm nút: 205/588 = 34,9%.

- **Khác ở đâu, vì sao:**

  | | AI | Nhóm | Vì sao khác |
  |---|---|---|---|
  | Người dùng chat | 299 | 205 (trong cửa sổ) | (1) AI **không lọc tài khoản**: 8 tài khoản `dev` / `(không ghi)` với 164 tin. (2) AI **không giới hạn thời gian**: 86 người chỉ chat trước 07/10, ngoài cửa sổ đo (ngã rẽ N2) |
  | Mẫu số | 2.115 / 673 / 594 | 588 người hoạt động | AI tự dựng mẫu số "hoạt động" bằng video ∪ chat, mỗi file một khoảng thời gian. Không có mẫu số nào trùng định nghĩa người hoạt động |
  | "Dùng" là gì | Có ≥ 1 dòng trong file 05 | Có ≥ 1 tin **tự viết** | 40% tin là bấm nút (bôi đen slide, "Vì sao mình chọn sai câu này?") hoặc chép câu gợi ý. Bấm nút có dùng AI nhưng không phải người học tự hỏi |
  | "Trợ giảng AI" | Gộp mọi agent | Gộp mọi agent | AI tự in ra rằng có `Ducky Hay Hỏi` (bạn học AI) mà vẫn gộp chung, không hỏi lại "trợ giảng" là Snoop hay mọi AI |
  | 79 người "chỉ chat, không mở video" | Ghi là chưa mở video | Do log | File 04 chỉ ghi từ 06/10, còn file 05 ghi từ 16/09. 78/79 người này chat xong hết trước 06/10, nên không thể có dấu vết video. Đây là khoảng trống log, không phải hành vi (khớp ngã rẽ N2) |

  **Bên nào đúng hơn, theo tiêu chí nào:**
  - **Khác xa câu 1.** AI đưa ba con số 14% / 44% / 37%, gấp tới 3 lần nhau, và không nói nên dùng số nào. Con số 44,4% là sai lệch nặng nhất: mẫu số "video ∪ chat" kéo vào mọi người chat ở bất kỳ thời điểm nào, kể cả tài khoản test.
  - **Định nghĩa "dùng":** câu hỏi của sếp là về hành vi học. Nhóm đo người tự viết, vì bấm nút chỉ là gửi câu có sẵn (Chặng 3: 37% tin trong mẫu 300 là `bam_nut`). AI không xét điều này vì nhìn file 05 chỉ thấy các dòng, không đọc nội dung.
  - **Kết luận:** câu 1 AI gần đúng vì luật "xem hết" có một cách hiểu tự nhiên. Câu 2 AI lệch xa vì "dùng" và "người học" đều cần quyết định (lọc tài khoản, cửa sổ thời gian, bấm nút có tính không). AI không đưa ra quyết định nào mà rải nhiều mẫu số. **AI chạy được phép tính, nhưng các ngã rẽ thì nhóm phải tự quyết.**

## Dashboard (Bước 5)

**Ảnh dashboard:** [`dashboard/dashboard.png`](dashboard/dashboard.png) · **Nguồn:** [`dashboard/dashboard.xlsx`](dashboard/dashboard.xlsx), mỗi phần A / B / C một sheet, kèm biểu đồ Excel. Sinh bởi [`scripts/08_dashboard_xlsx.py`](scripts/08_dashboard_xlsx.py) từ cùng các bảng tổng hợp với ảnh PNG.
- script [`scripts/07_dashboard.py`](scripts/07_dashboard.py) vẽ ảnh từ các bảng đã tổng hợp trong [`dashboard/data/`](dashboard/data/) và [`clean/metrics.json`](clean/metrics.json);
- không có data gốc hay chữ người học;
- chạy lại toàn bộ: `python work/scripts/01_filter_accounts.py` … `07_dashboard.py` theo thứ tự.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Activation 7 ngày | **30,0%** (160) · so với "mở video" 98,7% | Xem hết ≥ 1 video (phủ ≥ 90%, gộp đoạn trùng) trong 7 ngày kể từ ngày có dấu vết đầu tiên | 533 người hoạt động có ngày đầu ≤ 23/11 | Outcome |
| North Star · buổi học chủ động | **8,2%** tuần 23/11 · so với 11,7% (09/11), 18,7% (16/11) | Trong tuần, cùng một ngày học: xem hết ≥ 1 video **và** tự tạo ý (tin tự viết cho AI, không tính bấm nút hay chép gợi ý; hoặc viết sổ) | Người có ≥ 1 ngày hoạt động trong tuần (245 tuần 23/11) | Outcome |
| Retention tuần 1 · cohort 09/11 | **43,5%** · tuần 2: 40,3% · nếu đếm phiên: 25,3% | Có ≥ 1 ngày hoạt động ở tuần kế tiếp tuần đầu tiên | 352 người có dấu vết đầu tiên trong tuần 09/11 | Outcome |
| Xem hết video | **41,2%** · chỉ cặp đã phát ≥ 1 giây: 69,2% | Cặp người × video có phủ ≥ 90% | 4.931 cặp người × video đã mở | Output |
| Tự viết cho trợ giảng AI | **28,6%** · tính cả bấm nút: 34,9% | Có ≥ 1 tin tự viết. **Không** tính tin bấm nút (40,0% tin) hay tin chép nguyên câu gợi ý slide | 588 người hoạt động 07/10–30/11 | Output |
| Sổ hiểu bài · viết ≥ 1 ý | **8,1%** · mở sổ 36,7% · 64% người viết đã viết lại sau nhận xét | Viết ≥ 1 ý trong sổ (file 07) | 308 người hoạt động từ 17/11 thuộc lớp `AI20K Level 3-4` | Output (viết lại sau nhận xét: outcome) |

Dưới thẻ có một dòng **chỉ số canh chừng**:
- hỏi lại cùng câu: 11,9%;
- "xem hết" giả nhờ tua tới cuối: 4,9% cặp có `video_ended`;
- độ trễ AI: p50 2,4 giây, p90 4,7 giây.

### B. Theo tính năng
- **Video · bỏ dở ở đâu?** Đường "% cặp đã phát tới mốc x%", tính trên 2.935 cặp đã phát ≥ 1 giây.
  - Rơi mạnh nhất ở 20% đầu video (94,7% → 82,2%), rồi đi ngang. 67,3% cặp phát tới giây cuối.
  - Trước đó còn một chỗ rơi lớn hơn mà biểu đồ không thấy: **1.996/4.931 cặp (40%) mở video mà không phát giây nào**.
- **Trợ giảng AI · hỏi lúc nào, ở đoạn nào?** Biểu đồ chấm: vị trí trong video (% độ dài) × ngày học. Có 1.313 tin nối được với video (thêm phát hiện: tên video ở file 05, bỏ thư mục và đuôi `.txt`, khớp được 79% mã video ở file 03).
  - Tin tự viết dồn ở **20% đầu (40,3%)** và **20% cuối (23,7%)** video.
  - Tin bấm nút dồn ở cuối video, nơi có slide câu gợi ý.
  - Ngày học 1 có nhiều tin nhất (408 tin).
- **Sổ hiểu bài · từ 17/11 ai dùng, dùng tới đâu?** Ba đường theo ngày: số người mở sổ, được nhận xét, viết lại sau nhận xét.
  - Phễu: 308 thấy được → 113 mở → 25 viết → 16 viết lại.
  - Đỉnh **27/11: 45 người mở sổ** trong một ngày, gấp khoảng 5 lần ngày thường. Cùng ngày là đợt xem bù video: p90 ngày xem của hầu hết ngày học rơi vào 26–28/11.

### C. Phân nhóm người dùng (điền ở Chặng 4)

Ba nhóm (định nghĩa ở [`4-segments.md`](4-segments.md)):
- Ghé qua: 302 người (51,4%);
- Học đều: 206 người (35,0%);
- Học chủ động (pro): 80 người (13,6%).

Biểu đồ cột so 3 tính năng giữa các nhóm: % xem hết ≥ 1 video (11% · 48% · 81%), % dùng trợ giảng AI, % mở sổ. Video không dùng để chia nhóm, nên khác biệt ở video là khác biệt thật, không do cách chia.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Mở video gần như ai cũng làm, xem hết thì không.** 98,7% người mới mở video trong 7 ngày đầu, nhưng chỉ 30,0% xem hết ≥ 1 video. 40% cặp người × video mở mà không phát giây nào; trong cặp có phát, rơi 12 điểm ở 20% đầu | Người học mở để "lướt" hoặc xem danh sách. Video có thể không tự phát. Một số mở nhiều video cùng lúc. Đầu video là phần chào và giới thiệu, dễ bỏ | Kiểm: mở mà không phát là do không bấm phát hay do trình phát lỗi (cần sự kiện `video_play_clicked`). Thử rút ngắn phần mở đầu video. Theo dõi activation theo tuần |
| 2 | **Kiểm H1: tự viết cho AI ở tuần đầu đi kèm quay lại, nhưng phần lớn là do mức tham gia chung.** Cohort 09/11: tự viết ≥ 1 tin tuần đầu → quay lại tuần 1 là 59,5% (44/74), không tự viết là 39,2% (109/278). Nhưng chỉ xét người đã xem hết ≥ 1 video tuần đầu: 74,5% (35/47) so với 71,4% (40/56), chênh còn 3 điểm | Người tự viết cũng là người học nhiều hơn nói chung. Xem hết video đã giải thích phần lớn chênh lệch | **H1: chưa đủ chứng cứ** (chênh lệch còn lại nhỏ, mẫu 47 và 56 người). Muốn biết AI có làm người học quay lại không thì cần thử nghiệm A/B (ví dụ bật hoặc tắt bạn học AI hỏi ngược) |
| 3 | **Kiểm H3: câu hỏi tự viết dồn đúng chỗ video rơi mạnh nhất.** 40,3% tin tự viết rơi vào 20% đầu video, đúng đoạn rơi 12 điểm (lớn nhất). 20% cuối có 23,7% tin và rơi thêm 6,5 điểm. Đoạn giữa (20–80%) chỉ có 36% tin và rơi tổng 7,6 điểm | Đầu video người học chưa nắm bối cảnh nên hỏi "bài này nói gì". Cuối video là slide câu gợi ý và bạn học AI hỏi ngược | **H3: đúng một phần.** Trùng vị trí, nhưng chưa phân biệt được "hỏi vì khó" hay "hỏi trước khi xem" (HV2F457E hỏi ở giây 0 rồi chuyển tab). Kiểm tiếp: người hỏi ở 20% đầu có xem tiếp tới hết không |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
- **H1** (tự viết → quay lại): **chưa đủ chứng cứ.** Chênh 20 điểm thô, nhưng chỉ còn 3 điểm khi kiểm soát việc xem hết video (insight 2).
- **H2** (viết sổ → xem hết nhiều hơn): **chưa đủ chứng cứ.**
  - Sau 17/11, người viết sổ xem hết trung bình 4,0 video, người mở mà không viết 3,9, người không mở 1,8.
  - Nhưng trung vị của người viết chỉ là 1, mẫu chỉ 25 người. Kỳ trước và sau 17/11 dài khác nhau (1 tuần so với 2 tuần).
  - Trước 17/11, người viết sổ xem hết trung bình 1,8 video, thấp hơn người không mở (3,7). Có thể sổ thu hút người học muộn, chưa thể nói sổ làm họ học nhiều hơn.
- **H3** (hỏi AI ở chỗ khó): **đúng một phần** (insight 3).
