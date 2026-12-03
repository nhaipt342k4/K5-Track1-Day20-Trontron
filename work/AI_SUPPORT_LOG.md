# AI Support Log

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| 2 · Ngã rẽ N2, N3 | Claude Code (Claude Opus 5.5): đo ngày bắt đầu ghi của từng file, viết `scripts/02_n2_n3.py` (gộp đoạn trùng, đếm theo cặp và theo lượt mở), tìm các cặp có `video_ended` nhưng phủ thấp, chọn mẫu 10 cặp kiểm tay | (Nhóm kiểm và điền.) Hai lần số ra trùng đáng ngờ (588 = 588) phải kiểm lại bằng phép so tập; kết quả là trùng thật. Luật R2 chưa xét tốc độ phát (rất ít dòng khác 1×) và chưa xét người để video chạy ở tab khác | |
| 2 · Lọc tài khoản | Claude Code (Claude Opus 5.5): đếm hành vi theo `nhom_lop`, đọc tin chat của các nhóm lạ, viết `scripts/01_filter_accounts.py`, tính số chính theo 3 phương án | (Nhóm kiểm và điền.) Lưu ý: luật nhận tin bấm nút đang so tiền tố câu, chưa bắt tin chép nguyên câu gợi ý trên slide. Kết luận "UAT" cho `(không ghi)` là suy từ ngày tạo và hành vi, không có nhãn xác nhận | |
