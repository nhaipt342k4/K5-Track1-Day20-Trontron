# Ôn bảo vệ · 5 phút

Coach sẽ làm 2 việc:
1. Chỉ vào **một con số** và hỏi: tính từ file nào, bằng luật nào, tính cách khác thì ra bao nhiêu?
2. Chọn **một ngã rẽ** và hỏi: sao nhóm chọn cách này?

Mỗi người nắm chắc phần của mình, và đọc qua phần của người khác.

---

## 1. Câu chuyện 30 giây (ai mở đầu cũng được)

> Nhóm đo Preclass sau khi lọc tài khoản test, còn **588 người hoạt động** (07/10–30/11).
> - Gần như ai cũng **mở** video (98,7%), nhưng chỉ **30%** xem hết một video trong tuần đầu.
> - Mỗi tuần chỉ **8–19%** có "buổi học chủ động": cùng một ngày vừa xem hết video vừa tự tạo ý.
> - Phát hiện chính: ý riêng của người học xuất hiện khi **bạn học AI hỏi ngược**. Trả lời bạn học AI là tin sâu **45%**, tự hỏi chỉ **13%**. Nhưng chỉ **10%** người thấy bạn học AI từng trả lời lại.
> - Trả lời sếp: **chưa đủ chứng cứ** để nói sản phẩm giúp hiểu bài, vì log không ghi đúng hay sai ở câu hỏi giữa video.

---

## 2. Các con số chính: file, luật, tính khác thì ra bao nhiêu

| Con số | Tính từ | Luật | Mẫu số | Nếu tính cách khác |
|---|---|---|---|---|
| **588** người hoạt động | 02, 04, 05, 07, 08 | Có ≥ 1 dấu vết do người học tạo trong 07/10–30/11. **Không** tính file 06 vì hệ thống tự sinh | (sau khi lọc N1) | Mọi file, mọi lúc: 674 |
| **Activation 30,0%** (160/533) | 04 + 03 | Xem hết ≥ 1 video trong 7 ngày kể từ ngày có dấu vết đầu tiên | 533 người có ngày đầu ≤ 23/11 (đủ 7 ngày quan sát) | "Mở video" thay cho "xem hết": 98,7% |
| **Xem hết 41,2%** (2.032/4.931) | 04 + 03 (độ dài) | Cặp người × video; gộp đoạn trùng, phủ ≥ 90% | 4.931 cặp đã mở | `video_ended`: 40,1% · cộng thẳng đoạn: 42,4% · theo lượt mở: 22,3% |
| **North Star 11,7% · 18,7% · 8,2%** | 04 + 05 + 07 | Trong tuần, cùng một ngày học: xem hết ≥ 1 video **và** tự tạo ý (tin tự viết hoặc viết sổ) | Người có ≥ 1 ngày hoạt động trong tuần: 402 · 203 · 245 | Trước khi bỏ tin chép gợi ý: 49 · 43 · 22 người (nay 47 · 38 · 20) |
| **Retention tuần 1 = 43,5%** (cohort 09/11) | 02, 04, 05, 07, 08 | Có ≥ 1 **ngày** hoạt động ở tuần kế tiếp | 352 người có dấu vết đầu tiên trong tuần 09/11 | Đếm phiên `session_started`: 25,3% |
| **Tự viết cho AI 28,6%** (168/588) | 05 | ≥ 1 tin **tự viết**; bỏ tin bấm nút và 129 tin chép nguyên câu gợi ý | 588 | Tính mọi tin: 34,9% (205/588) · mọi lúc, không lọc kỳ: 43,2% |
| **Tin bấm nút 40,0%** | 05 | Bắt đầu bằng "giải thích giúp mình đoạn này…" hoặc "Vì sao mình chọn sai câu này?", **cộng** tin chép nguyên câu gợi ý | Tin từ 07/10 | Chỉ so tiền tố: 526 tin thay vì 655 |
| **Sổ hiểu bài 8,1%** (25/308) | 07 | Viết ≥ 1 ý | 308 người hoạt động từ 17/11, lớp AI20K Level 3-4 (lớp duy nhất có sổ) | Mở sổ / 588: 19,2% · mở sổ / 308: 36,7% |
| **Pro 80 người** (13,6%) | 05, 07 + số ngày | ≥ 3 ngày **và** (≥ 3 tin chủ động hoặc viết ≥ 1 ý sổ) | 588 | Ngưỡng ≥ 5 tin: 62 · "ghé qua" ≤ 3 ngày: 65 |
| **45% so với 13%** | 05 + nhãn A | Tin `hoi_sau` + `neu_y_rieng` của 4 pro user: trả lời bạn học AI 19/42, tự hỏi 17/132 | 174 tin của 4 pro user | Mẫu nhỏ (4 người), là dấu hiệu chứ chưa phải kết luận |
| **Canh chừng** | 05, 04 | Hỏi lại cùng câu 11,9% · "xem hết" giả nhờ tua 4,9% cặp có `video_ended` · độ trễ AI p50 2,4 giây, p90 4,7 giây | | |

---

## 3. Năm ngã rẽ: chọn gì, vì sao (một câu)

| Ngã rẽ | Nhóm chọn | Vì sao (câu để nói) | Phương án kia |
|---|---|---|---|
| **N1 · Lọc tài khoản** (Cường) | Bỏ `dev`, `labcoach-k3`, `(không ghi)`, tổng 79 tài khoản | `(không ghi)` không thuộc lớp nào, được tạo lẻ và chỉ hoạt động 1–2 ngày đúng ngày ra tính năng mới, nên giống UAT. Bỏ nhầm chỉ mất 9 người (1,3%); giữ nhầm làm bẩn 7% nhóm Sổ hiểu bài. Đây là suy luận, không có nhãn xác nhận | Giữ `(không ghi)`: 683 người · 2.079 tin |
| **N2 · Ai hoạt động** (Cường) | 07/10–30/11, chỉ tính dấu vết người học tạo | Chat ghi từ 16/09 nhưng video mới ghi từ 06/10. Lấy mọi lúc thì người chat tháng 9 không thể có video, nên mọi tỷ lệ chéo tính năng bị lệch | 674 người · AI 43,2% |
| **N3 · Xem hết** (Cường) | Cặp người × video, gộp đoạn trùng, ≥ 90% | `video_ended` làm giả được bằng cách tua tới cuối: 61 cặp có `ended` mà phủ dưới 50%. Cộng thẳng không gộp thì 19% cặp vượt 100% | `ended` 40,1% · lượt mở 22,3% |
| **N4 · Sổ hiểu bài** (Cường) | Viết ≥ 1 ý / người thấy được sổ | Sổ ra 17/11 và chỉ lớp AI20K L3-4 thấy. Chia cho người chưa từng thấy là phạt tính năng. Mở mà không viết: 88/113 người | Mở / 588: 19,2% |
| **N5 · Quay lại** (Cường) | Đếm **ngày** hoạt động, theo tuần học | 94 người có ≥ 2 ngày hoạt động nhưng chỉ ≤ 1 phiên: app giữ phiên cũ, nên đếm phiên sẽ đếm thiếu | Đếm phiên: 25,3% thay vì 43,5% |

---

## 4. Câu hỏi khó có thể gặp

**"Sao không dùng `video_ended` cho đơn giản?"**
Vì làm giả được bằng cách tua: 97 cặp có `ended` mà phủ dưới 90%. Hai cách ra tổng gần nhau (40,1% so với 41,2%) chỉ vì sai hai chiều bù nhau: 249 cặp bị xếp sai.

**"Luật xem hết đã kiểm chưa?"**
Kiểm tay 10 cặp, khớp 10/10. Giới hạn: mẫu ngẫu nhiên chưa trúng cặp nào "tua tới cuối", nên chưa kiểm đúng chỗ khó nhất.

**"Nhãn model tin được tới đâu?"** (Hà Anh)
Ba người gắn tay khớp nhau 87–93%. Model v1 khớp 23/30, v2 khớp 10/15 ở nửa sau. Ba tin lệch là tin chép câu gợi ý: model biết đó là câu chép, người gắn tay thì không. Theo luật 10, model đúng.

**"AI trả lời khác số của nhóm, bên nào đúng?"** (Nhài)
Gemini tự chọn đúng luật gộp đoạn, nhưng không lọc tài khoản và không giới hạn thời gian. Nó đưa 3–6 con số với nhiều mẫu số mà không chọn số nào. Câu "dùng AI" lệch nhiều nhất: 14% / 44% / 37% so với 28,6% của nhóm.

**"Sao North Star tuần 23/11 giảm còn 8,2%?"**
Tử số giảm (20 người, so với 38 tuần trước) trong khi mẫu số tăng (245 so với 203). Một giải thích có thể là đợt xem bù 26–28/11: nhiều người vào xem dồn nhưng không tự tạo ý. Nhóm chưa kiểm giả thuyết này, nên nói rõ đây là phỏng đoán.

**"AI có làm người học quay lại không?"** (H1)
Chưa đủ chứng cứ. Chênh 20 điểm khi so thô, nhưng chỉ còn 3 điểm khi chỉ so người đã xem hết video. Muốn biết thì phải thử A/B, ví dụ bật hoặc tắt bạn học AI hỏi ngược.

**"HV2F457E nhắn nhiều sao không coi là pro thật?"** (Hà Anh)
Chỉ 6% tin là sâu, và 422/506 dấu vết video là chuyển tab: nhắn nhiều nhưng không học sâu.

**"Thiếu tracking gì?"**
Sự kiện trả lời câu hỏi giữa video: đáp án đã chọn, đúng hay sai, lần thử thứ mấy. Có nó mới trả lời thẳng được câu "có giúp hiểu bài không".

---

## 5. Ai trả lời phần nào

| Người | Nắm chắc |
|---|---|
| **Kiên Cường** | Lọc tài khoản và 5 ngã rẽ N1–N5, kiểm tay 10 cặp, Chặng 1, chân dung HV2CCF09 |
| **Hà Anh** | Bộ metric, North Star, retention, 3 giả thuyết; Chặng 3 (nhãn, prompt v1 → v2, độ khớp); chân dung HV2F457E |
| **Nhài** | Dashboard A-B-C, đối chiếu Gemini, phân nhóm, chân dung HV949369 và HVFE6ABE, trả lời sếp |
