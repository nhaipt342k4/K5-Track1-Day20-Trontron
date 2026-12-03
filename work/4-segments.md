# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Script: [`scripts/06_segments.py`](scripts/06_segments.py) · Kết quả từng người: [`clean/segments.csv`](clean/segments.csv) (chỉ số đếm, không có chữ). Mọi số tính trên **588 người hoạt động** từ 07/10 đến 30/11, sau khi lọc tài khoản ở N1 (N2).

## Định nghĩa nhóm

Chia theo hai trục, chỉ dùng số đếm hành vi:
- **Độ đều đặn:** số ngày có hoạt động.
- **Mức chủ động:** số tin tự viết cho trợ giảng, cộng số lần trả lời bạn học AI. Không tính tin bấm nút hay tin chép nguyên câu gợi ý. Cộng thêm việc có viết Sổ hiểu bài hay không.

**Video không dùng để chia nhóm**, để còn dùng được khi so sánh giữa các nhóm.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---:|---:|
| Ghé qua | ≤ 2 ngày có hoạt động | 302 | 51,4% |
| Học đều | ≥ 3 ngày có hoạt động; < 3 tin chủ động với AI và không viết sổ | 206 | 35,0% |
| **Học chủ động (pro)** | ≥ 3 ngày có hoạt động; **và** (≥ 3 tin chủ động với AI **hoặc** viết ≥ 1 ý trong sổ) | **80** | **13,6%** |

**Độ nhạy của ngưỡng:**

| Ngưỡng | Ghé qua | Học đều | Pro |
|---|---:|---:|---:|
| Ngưỡng chọn (≤ 2 ngày, ≥ 3 tin) | 302 | 206 | 80 |
| Đổi ngưỡng chủ động lên ≥ 5 tin | 302 | 224 | 62 |
| Đổi ngưỡng "ghé qua" lên ≤ 3 ngày | 389 | 134 | 65 |

Nhóm pro dao động 62–80 người, đủ đông để so sánh. Có 10/80 người vào nhóm pro chỉ nhờ viết sổ.

**Đã kiểm nhóm pro không lẫn tài khoản test, UAT, nội bộ:**
- Cả 80 người đều qua bộ lọc N1: không thuộc `dev`, `labcoach-k3`, `(không ghi)`.
- 77 người thuộc `AI20K Level 3-4`, 2 người thuộc `3B`, 1 người thuộc `3A`.
- Người nhắn nhiều nhất toàn data (81 tin) là tài khoản `dev`, đã bị loại ở N1. Không lọt vào nhóm pro.
- Không ai trong nhóm pro "nhiều" chỉ vì bấm nút: bấm nút không được tính vào trục chủ động.
- Một trường hợp để video chạy ở tab khác: HV2F457E, 422/506 dấu vết video là chuyển tab. Xem phần chân dung bên dưới.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video: % người xem hết ≥ 1 · trung vị số video xem hết · tỷ lệ xem hết / video đã mở | Trợ giảng AI: % có dùng (kể cả bấm nút) · TB tin tự viết · TB trả lời bạn học AI · TB tin bấm nút | Sổ hiểu bài: % mở · % viết |
|---|---|---|---|
| Ghé qua (302) | 10,9% · 0 · 17,8% | 20,2% · 0,65 · 0,01 · 0,11 | 9,9% · 2,0% |
| Học đều (206) | 47,6% · 0 · 58,2% | 32,0% · 0,25 · 0,02 · 1,42 | 22,3% · 0% (theo định nghĩa) |
| **Pro (80)** | **81,2% · 6 · 67,7%** | 97,5% · 7,09 · 2,01 · 4,12 | 46,2% · 23,8% |

**Mức sâu của tin nhắn theo nhóm** (mẫu 300 tin đã gắn nhãn A ở Chặng 3, nối với nhóm):

| Nhóm | Tin trong mẫu | % `hoi_sau` + `neu_y_rieng` | % `bam_nut` | % `coc_loc` + `ngoai_bai` |
|---|---:|---:|---:|---:|
| Ghé qua | 38 | 7,9% | 13,2% | 34,2% |
| Học đều | 60 | **0%** | 83,3% | 8,3% |
| Pro | 164 | 18,3% | 34,1% | 7,3% |
| Người chỉ hoạt động trước 07/10 | 38 | 7,9% | 0% | 57,9% |

**Đọc bảng:**
- **Video là chỗ khác biệt rõ nhất**, và trục này **không** dùng để chia nhóm. Pro xem hết ≥ 1 video gấp 1,7 lần nhóm Học đều (81,2% so với 47,6%). Tỷ lệ xem hết trên video đã mở của pro cũng cao hơn (67,7% so với 58,2%).
- **Nhóm Học đều hỏi AI gần như chỉ bằng nút bôi đen:** 83% tin của họ là bấm nút, không tin nào sâu.
- **Nhóm Ghé qua:** 34% tin là chào hỏi hoặc ngoài bài. Đây là người thử app trong 1–2 ngày rồi bỏ.
- ⚠️ Pro có ít tin bấm nút hơn **một phần do cách chia nhóm**: pro phải có ≥ 3 tin tự viết. Vì vậy chỉ so % sâu (`hoi_sau` + `neu_y_rieng`), vì đây không phải tiêu chí chia nhóm. Ngay cả trong nhóm pro, chỉ 18% tin là sâu.

## Chân dung 4 pro user

**Cách chọn 4 người:** trong 80 pro, chọn 4 người có nhiều tin chủ động nhất nhưng **khác kiểu nhau**:
- tự hỏi nhiều nhất;
- trả lời bạn học AI nhiều nhất;
- cân bằng giữa hỏi và trả lời;
- người viết Sổ hiểu bài nhiều nhất.

Cả 4 thuộc `AI20K Level 3-4`. Mọi tin của 4 người được gắn nhãn A (174 tin), dùng Claude Opus 5.5 theo prompt v1 rồi người đọc soát lại.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV949369 | 8 ngày trong 4 tuần: 5 ngày liền đầu khoá (08–12/11), nghỉ 10 ngày, rồi 22/11, 23/11, 26/11. Buổi chat dài nhất là đêm 08/11 (22h–0h45) | Ngày 1 và 4: khái niệm nền (AI/ML/DL, temperature, attention), rồi chuyển hẳn sang "tóm tắt phần này". Hỏi rải khắp video (vị trí 68–363 giây) | 36 tin: `neu_y_rieng` 6 · `hoi_sau` 3 · `tu_hoi` 17 (10 là xin tóm tắt) · `bam_nut` 7 (5 chép câu gợi ý) · `dap_ngan` 3 | **Sâu ở buổi đầu, rồi nhạt dần.** Đêm 08/11 tự diễn đạt lại khái niệm bằng lời mình (T00660, T00662) và tự đặt ví dụ temperature (T00669). Sau buổi đầu (từ 0h 09/11), 11/15 tin là xin tóm tắt (T01168, T01906) | Để **hiểu**: xem hết 23/24 video, không tua qua câu hỏi. Về sau dùng AI như máy tóm tắt thay vì tự tóm | 3 tốt (T00676 xác nhận và mở rộng; T00679 tính lại phép cộng token; T00696 trả đúng thuật ngữ). 1 lạc: T00669 bàn về quiz thay vì xác nhận ví dụ của người học. 1 tốt: T01781 đổi cách tóm khi bị hỏi lại | Phùng Thị Nhài |
| HVFE6ABE | 15 ngày trong 3 tuần (09–25/11), gần như mỗi ngày trong tuần; giờ trung vị 11h | Gần như mọi ngày học 1–12. Hỏi chủ yếu bằng nút bôi đen câu gợi ý, và hỏi vì sao chọn sai sau quiz | 51 tin: `bam_nut` 30 · `tu_hoi` 10 · `neu_y_rieng` 6 · `hoi_sau` 4 · `dap_ngan` 1 | **Sâu, nhưng chủ yếu ở Sổ hiểu bài, không ở chat.** 59% tin là bấm nút. Sổ hiểu bài: 19 ý (ngày 1–2), trung vị 35 chữ/ý, 29 lần nhờ nhận xét, 10 lần nghe lại đoạn giảng. Trong chat có lúc tự so sánh rất tốt (T01491, T01681) | Để **hiểu**: xem hết 53/57 video. Bấm "Vì sao mình chọn sai câu này?" 11 lần, có lần hỏi tiếp về khái niệm (T01707) | 2 tốt (T01491 so sánh tính tiền; T01681 chỉnh phép ví agent card). **2 từ chối nhầm hoặc lạc:** T00833 nói "chưa có căn cứ trong bài" dù khái niệm vừa được giảng; T00972 trả lời bằng câu chào đầu bài, không liên quan. 1 không trả lời đúng câu hỏi: T01707 hỏi cách tính confusion matrix, AI nhắc lại đáp án quiz | Phùng Thị Nhài |
| HV2F457E | 15 ngày trong 3 tuần (10–28/11), rải đều mọi thứ trong tuần; nhiều buổi chat đêm (22h–0h30) | Phần lớn hỏi khi video **đang ở giây 0**, chưa xem: khái niệm chung (AI, LLM, MCP), "nội dung chính hôm nay"; xin file, slide, gửi email, gọi điện | 49 tin: `tu_hoi` 28 · `coc_loc` 8 · `ngoai_bai` 8 · `hoi_sau` 2 · `neu_y_rieng` 1 · `dap_ngan` 1 · `bam_nut` 1 | **Chỉ nhắn nhiều.** Chỉ 3/49 tin sâu (6%). Hỏi lặp gần y nhau 3 lần (T01382–T01384; T01385, T01389, T01391), chào liên tục (T01317–T01325), đòi tài liệu hay email (T01323, T01380), dò mã API (T01381). Video: chỉ xem hết 4/16, **422/506 dấu vết video là chuyển tab** | Để **lấy thông tin, tóm tắt**, không để hiểu: hỏi trước khi xem, không tự nêu ý. Có một chuỗi ngắn đi sâu khi được bạn học AI hỏi ngược (T00995, T00997) | 3 tốt (T00987 giải thích API bằng ví dụ đời sống; T00992 sửa lại khi người học chỉ ra AI hiểu nhầm; T01336 từ chối gửi email nhưng vẫn tóm tắt). **1 lạc:** T00918 hỏi máy tính cầm tay có phải AI không, AI lại trả lời về câu quiz phân loại cảm xúc. 1 rối: T01381 không từ chối rõ mà trích câu chào đầu bài | Trần Thị Hà Anh |
| HV2CCF09 | 5 ngày trong 2 tuần (10, 11, 12, 15, 17/11). Hai buổi dài: sáng 11/11 (9h30–10h26) và tối 15/11 (22h54–23h24) | Ngày học 3, 5, 8: chatbot hay agent, đánh giá trước khi ra mắt, workflow hay multi-agent. **30/38 tin là trả lời bạn học AI** đang hỏi ngược trong khung thảo luận | 38 tin: `dap_ngan` 22 · `neu_y_rieng` 12 · `tu_hoi` 2 · `hoi_sau` 2 | **Sâu thật nhưng không đều.** 12/38 tin nêu ý có lý do (T01004, T01422, T01441). Khi bị bạn học AI hỏi dồn 3–4 lượt liên tiếp, câu trả lời ngắn dần, có lúc dừng hẳn (T01001 "mình nghĩ là không rối"; T01420 "mình ko biết") | Để **hiểu**: không hỏi đáp án, không tua (0 lần tua). Xem hết 21/23 video rồi mới vào thảo luận | 4 tốt (T00994 chỉ rõ phần đúng và phần thiếu; T01011 sửa hiểu nhầm "mô hình kém"; T01420 giải thích luôn khi người học bí; T01426 xác nhận đúng chỗ then chốt). **1 sai:** T00980 người học trả lời B, AI lại nói "đáp án đúng là B chứ không phải C", mâu thuẫn với chính câu trả lời của người học | Đào Kiên Cường |

## So với số đông

*(Điền sau khi đủ 4 chân dung.)*

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1.
2.

**Đề xuất cho sản phẩm:**

**Sự kiện còn thiếu:**

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ):

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| | | |
| | | |
| | | |

**Một đề xuất cho đội sản phẩm:**

**Một điều tracking còn thiếu:**
