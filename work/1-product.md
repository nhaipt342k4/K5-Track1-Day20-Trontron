# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Mở Lớp học AI và chọn bài | `02_app_sessions.csv`: `view_opened` | `thoi_diem_vn`, `man_hinh` | Cho biết đã mở màn `classroom`; không cho biết người học đã xem nội dung nào. |
| Xem hết một video dài 6:10 | `04_video_events.csv`: `video_opened`, `video_segments_flushed`, `video_ended` | `thoi_diem_vn`, `video`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi` | Có thể theo dõi video được mở và các đoạn trình phát ghi nhận; `video_ended` không tự chứng minh mọi đoạn đã được xem tập trung. |
| Trả lời câu hỏi giữa video | Chưa thấy sự kiện/cột ghi câu trả lời và đúng-sai trong các file được mô tả; `04_video_events.csv` có `video_seeked` và `tua_qua_cau_hoi` | `su_kien`, `tua_qua_cau_hoi` | Có thể thấy tua qua câu hỏi, nhưng không thấy đáp án của người học hay đáp án đó đúng không. |
| Hỏi Snoop trong box chat | `05_tutor_chat.csv`: một dòng tin người học, kèm câu trả lời AI | `ma_tin`, `kenh`, `kieu`, `cau_hoc_vien_viet`, `cau_ai_tra_loi` | Ghi nội dung hỏi-đáp. Tin trong ảnh giúp hiểu token hóa tiếng Việt và so sánh với tiếng Anh, nhưng chưa có ví dụ cụ thể số token của từng từ; log không chứng minh câu trả lời đã giải quyết hết thắc mắc. |
| Bôi đen chữ trên slide rồi hỏi trong box chat | `05_tutor_chat.csv` | `ma_tin`, `kenh`, `kieu`, `cau_hoc_vien_viet` | Có thể thấy câu hỏi do app điền sau thao tác bôi đen; bản thân câu hỏi không cho biết người học đã hiểu đoạn được hỏi hay chưa. |
| Trả lời bạn học AI trong box chat | `05_tutor_chat.csv`, đối chiếu lời bạn học AI trong `06_ai_classmate_messages.csv` | `kieu`, `agent_duoc_goi`, `dang_tra_loi_loi_ai_ma`, `loi_ai_ma` | Cho biết có tương tác và lời AI nào được trả lời; không tự đo được độ sâu hay chất lượng câu trả lời của người học. |
| Viết ý hiểu vào Sổ hiểu bài và nhờ Snoop nhận xét | `07_notebook_entries.csv`, `08_notebook_events.csv` | `che_do`, `y_chinh`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `su_kien` | Ghi nhận ý đã viết và thao tác nhận xét; không có điểm đạt/không đạt được tính sẵn, nên nhận xét của Snoop chưa phải bằng chứng chắc chắn rằng người học đã hiểu. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp của Kiên Cường): ![](./img/snoop-1.png)

Câu trả lời giúp tôi hiểu rõ hơn rằng một từ tiếng Việt có thể được tách thành nhiều token và cách này có thể khác với tiếng Anh. Tuy nhiên, tôi vẫn chưa rõ mỗi từ cụ thể sẽ tương ứng với bao nhiêu token; câu trả lời chưa đưa ví dụ thực tế.

**Ảnh của Hà Anh:** ![](./img/snoop-2.png)

Hỏi vì sao làm sản phẩm AI người ta hay nghĩ ngay tới chatbot. Snoop trả lời ba ý, rồi chỉ về đúng đoạn trong bài ("Nhìn thấy giải pháp trước khi thấy bài toán", mốc 01:53–02:33), kèm nút nhảy tới mốc video. Dấu vết của lượt này nằm ở `05_tutor_chat` (`kieu = question`). Các mốc video Snoop gợi ý thì log không ghi người học có bấm hay không.

**Ảnh của Nhài:** ![](./img/snoop-3.png)

Hỏi khi nào nên dùng Agent thay vì Rule hay Workflow. Snoop nói rõ "bài chưa tới phần đó", tóm tắt nguyên tắc chọn mức (Agent, Workflow, Rule) và hẹn Phần 4 sẽ nói kỹ. Trợ giảng bám nội dung buổi học ("grounding"), không trả lời vượt bài. Hỏi trước nội dung thì nhận được câu trả lời ngắn kèm lời hẹn. Log ghi được câu hỏi và câu trả lời, nhưng không ghi được việc người học có quay lại Phần 4 vì lời hẹn này hay không.

## Core Action Card (Bước 2)

**Core job của người học:** Tôi muốn nắm bắt trước ý chính của bài học để khi lên lớp có thể nhanh chóng hiểu toàn bộ bài và mở rộng kiến thức đó vào thực tế.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học chuẩn bị bài sắp học bằng cách xem nội dung, tự diễn đạt ý chính và xử lý chỗ chưa hiểu trước buổi học. Hoàn thành khi có thể giải thích ý chính bằng lời mình. | Người học giải thích được ý chính và kết nối hoặc mở rộng được với tình huống thực tế. Đây là giá trị mong muốn; North Star ở Chặng 2 dùng dấu hiệu gần đúng: trong cùng một ngày học, vừa xem hết ít nhất một video vừa tự tạo ý qua tin nhắn AI hoặc Sổ hiểu bài. | Mở app hay xem video chỉ ghi nhận hoạt động. Tự giải thích ý chính và kết nối kiến thức gần với mục tiêu học hơn; các log hiện tại chưa xác nhận chắc chắn người học hiểu hay áp dụng được. |
| Xem video | Người học xem bài giảng và xử lý các câu hỏi giữa video. Theo luật đo ở Chặng 2, một video được tính là xem hết khi các đoạn đã phát (gộp phần trùng) phủ ít nhất 90% thời lượng. | Người học hiểu nội dung và trả lời đúng câu hỏi giữa video. Bộ dữ liệu chưa ghi đáp án hay đúng-sai, nên metric xem hết ≥90% chỉ là dấu hiệu tiếp xúc với bài, chưa phải bằng chứng hiểu. | `video_ended` chỉ cho biết trình phát tới cuối; metric phủ ≥90% tốt hơn để đo phần video đã phát, nhưng cả hai đều không chứng minh người học trả lời đúng. |
| Trợ giảng AI | Người học tự hỏi Snoop về bài, hỏi tiếp để làm rõ, nêu cách hiểu của mình, hoặc trả lời câu hỏi gợi mở từ bạn học AI. Tình huống tôi gặp — trả lời sai, hỏi Snoop rồi trả lời đúng — là một đường đi có thể cho thấy tiến bộ. | Người học tự diễn đạt được ý hiểu, làm rõ hoặc sửa được hiểu sai. Chặng 2 dùng tin tự viết làm dấu hiệu xử lý bài; Chặng 3 phân biệt mức tương tác (đặc biệt `hoi_sau`, `neu_y_rieng`); Chặng 4 thấy câu trả lời bạn học AI hỏi ngược thường khơi gợi ý riêng sâu hơn. Chuỗi sai → hỏi Snoop → đúng vẫn là dấu hiệu mạnh hơn, nhưng data chưa nối được các bước đó. | Có tin nhắn hoặc nhận được câu trả lời AI là output. Tự giải thích, hỏi tiếp, hoặc trả lời có lý do cho thấy người học đang xử lý nội dung; số tin tự viết vẫn chưa tự nó chứng minh hiểu sâu. |
| Sổ hiểu bài | Người học tự viết ý chính bằng lời mình, đọc nhận xét của Snoop và viết/nhờ nhận xét lại nếu cần. | Người học giải thích ý chính chính xác sau khi xem phản hồi. Data ghi nhận có viết ý và số lần nhờ nhận xét; từ hai lần trở lên là dấu hiệu gần đúng của việc quay lại xử lý, không chứng minh chắc rằng đã sửa nội dung hay Snoop đã chấm “đạt”. | Mở Sổ hay gửi bài để nhận xét chưa chứng minh hiểu. Cần xem nội dung người học tự viết; log hiện tại không có điểm chất lượng hoặc lịch sử phiên bản để xác nhận việc sửa và mức hiểu. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action chuẩn bị bài thường xảy ra quanh từng buổi học: xem trước nội dung để theo kịp trên lớp, rồi có thể quay lại ôn sau buổi học. Vì vậy, nhịp dùng tự nhiên gắn với buổi/ngày học; để đo retention nhất quán trên dữ liệu hiện có, Chặng 2 chọn tuần học từ thứ Hai đến Chủ nhật.

**Quan sát từ data:** Trong `02_app_sessions.csv`, 1.939 sự kiện `session_started` trải trên 46 ngày; ngày 9/11 có 174 người bắt đầu phiên và ngày 10/11 có 157 người. Đây là các đợt hoạt động cao, nhưng riêng số phiên chưa chứng minh được chúng diễn ra trước buổi học. Theo phân tích N5 ở Chặng 2, nội dung của một ngày học thường được mở trong 1–2 ngày sau lần mở sớm nhất (ví dụ ngày học 6: lần mở sớm nhất 12/11, trung vị 13/11); 88% khoảng cách giữa các ngày hoạt động liên tiếp không quá 7 ngày. Điều này ủng hộ nhịp báo cáo theo tuần học và nhịp sử dụng gắn với bài học. Bộ dữ liệu không có lịch lớp, nên chưa thể xác nhận chính xác thời điểm trước hay sau buổi học.
