# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:**
- Lấy từ `05_tutor_chat.csv`, sau khi bỏ 79 tài khoản `dev`, `labcoach-k3`, `(không ghi)` (N1), còn 2.049 tin.
- Chọn ngẫu nhiên 50 tin bằng `pandas.DataFrame.sample(50, random_state=42)`.
- Đọc cả 50 tin, ghi nhu cầu của từng tin, rồi gộp thành 7 nhãn.
- Bộ B đo **nội dung nhu cầu**, không đo mức chủ động. Một tin bấm nút (nhãn A `bam_nut`) vẫn có nhãn B theo nội dung câu được tự điền.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Muốn hiểu một khái niệm, cơ chế hay một đoạn trong bài giảng: "là gì", "vì sao", "khác nhau thế nào", xin giải thích rõ hơn | T01431 ("Vậy RAG là gì?") | T01566 (bôi đen hỏi về causal mask) | Với `ap_dung_thuc_te`: nếu câu hỏi đặt khái niệm vào **tình huống của người học** (dự án, công việc, ví dụ tự nghĩ) thì là `ap_dung_thuc_te`. Hỏi khái niệm như trong bài thì là `hieu_khai_niem` |
| `lam_bai_tap` | Đang làm câu hỏi, quiz hay mini lab: hỏi vì sao chọn sai, gửi đáp án, xin giải từng bước, hỏi gợi ý | T01739 (nút "Vì sao mình chọn sai câu này?") | T01882 ("giải thích rõ từng phép tính") | Với `tra_loi_kiem_tra_hieu`: nếu đang trả lời câu **bạn học AI hỏi ngược** trong khung thảo luận (`kieu = reply`) thì là `tra_loi_kiem_tra_hieu`. Nếu đang làm **bài tập của khoá** (`dang_lam_bai` có giá trị, hoặc gửi đáp án A/B/C/D) thì là `lam_bai_tap` |
| `tra_loi_kiem_tra_hieu` | Trả lời câu hỏi bạn học AI đặt ra để thử mức hiểu của mình, hoặc nêu ý để AI xác nhận đúng sai | T00946 (trả lời vì sao mô hình không đọc sẵn đáp án) | T00873 ("không, vì câu đó khá mơ hồ") | Với `hieu_khai_niem`: nếu trong câu trả lời người học **xin AI giải thích lại** ("ý bạn là sao") thì nhu cầu là `hieu_khai_niem` |
| `ap_dung_thuc_te` | Muốn biết kiến thức áp dụng thế nào vào tình huống cụ thể: công việc, dự án, ví dụ tự đặt, "trường hợp X thì sao" | T00979 (tóm tắt hợp đồng có cần vòng lặp không) | T00760 (cách tách yêu cầu mơ hồ thành bài toán nhỏ) | Với `hieu_khai_niem`: xem luật ở dòng đầu. Ví dụ đến từ **chính người học** là `ap_dung_thuc_te`; ví dụ có sẵn trong bài là `hieu_khai_niem` |
| `on_tap_dinh_huong` | Muốn ôn hoặc định hướng: tóm tắt bài, nhắc lại ý chính, xem lại đoạn đã qua, hỏi cách học, nên học gì trước | T01168 ("Tóm tắt nội dung phần này") | T00705 (nhờ nhắc lại vì sao bài nói tới một ý) | Với `hieu_khai_niem`: xin **tóm tắt hoặc nhắc lại cả phần** là `on_tap_dinh_huong`; xin giải thích **một khái niệm** là `hieu_khai_niem` |
| `lop_hoc_ky_thuat` | Hỏi về lớp học, lịch, hạn nộp, tài khoản, cách dùng app, lỗi video hay lỗi âm thanh, các bạn học AI là ai | T01970 (hạn nộp lab) | T00036 (báo video lỗi tiếng) | Với `khac`: câu hỏi về **lớp hay app có mục đích rõ** thì là `lop_hoc_ky_thuat`; trêu bạn học AI, chào hỏi suông thì là `khac` |
| `khac` | Không có nhu cầu học hay hỗ trợ rõ: chào hỏi, gõ bừa, ký tự lẻ, trêu, thử phá hệ thống, chuyện ngoài khoá học | T00430 (gõ bừa) | T00429 ("..") | Nhãn còn lại. Chỉ dùng khi không xếp được vào 6 nhãn trên |

**Phân bố trong 50 tin:**

| Nhãn | Số tin | % |
|---|---:|---:|
| `hieu_khai_niem` | 19 | 38% |
| `tra_loi_kiem_tra_hieu` | 8 | 16% |
| `lam_bai_tap` | 7 | 14% |
| `on_tap_dinh_huong` | 5 | 10% |
| `lop_hoc_ky_thuat` | 4 | 8% |
| `ap_dung_thuc_te` | 3 | 6% |
| `khac` | 4 | 8% |

**Nhãn "khác" chiếm 4/50 = 8%** trong 50 tin, dưới mức 10%.

**Mỗi nhãn dẫn tới việc gì cho đội sản phẩm:**

| Nhãn | Việc đội sản phẩm có thể làm |
|---|---|
| `hieu_khai_niem` | Nếu nhãn này chiếm 40%, đoạn giảng nào bị hỏi nhiều thì cần thêm ví dụ hoặc giải thích ngay trong video |
| `lam_bai_tap` | Cải thiện phản hồi sau câu trả lời sai, gợi ý từng bước thay vì đưa đáp án |
| `tra_loi_kiem_tra_hieu` | Đo xem bạn học AI hỏi ngược có kéo người học nêu ý không. Đây là tính năng đặc trưng của Preclass |
| `ap_dung_thuc_te` | Nhu cầu cao nhất về độ sâu. Có thể thêm tình huống thực tế vào bài |
| `on_tap_dinh_huong` | Thêm tóm tắt cuối video, nút "xem lại đoạn trước"; nối với Sổ hiểu bài |
| `lop_hoc_ky_thuat` | Chuyển sang FAQ hoặc kênh hỗ trợ, để trợ giảng không phải trả lời "ngoài bài" |
| `khac` | Theo dõi để phát hiện thử phá hoặc spam |
