# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

> ⏳ **Cả ba người cần tự dùng thử app** và đối chiếu bảng này với những gì mình thấy. Cột 2–4 lấy từ [mô tả data](../docs/data-dictionary.md), và đã kiểm trên data thật (số trong ngoặc).

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, vào **Lớp học AI** | `02_app_sessions`: `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`) | `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** vào app lúc nào, bằng thiết bị gì. **Có thể nói sai:** quay lại app không chắc sinh `session_started` mới. 94 người có ≥ 2 ngày hoạt động mà chỉ ≤ 1 phiên, nên đếm phiên sẽ đếm thiếu số lần quay lại (N5). File chỉ ghi từ 25/09 |
| Xem video ≥ 3 phút | `04_video_events`: `video_opened` → `video_segments_flushed` (mỗi lần dừng, chuyển tab, rời trang, hết video) | `cac_doan_da_xem`, `ly_do_ghi`, `mo_tu_giay`, `so_lan_chuyen_tab` | **Nói được:** đoạn nào đã **phát**. **Không nói được:** người học có **nhìn** không. Video vẫn chạy khi đã chuyển tab: một pro user có 422/506 dấu vết là `hidden`. 40% cặp người × video mở mà không phát giây nào |
| Tua, xem tới cuối | `04_video_events`: `video_seeked`, `video_ended` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | **Có thể nói sai:** `video_ended` bắn ra cả khi **tua tới cuối**. 61 cặp có `video_ended` nhưng chỉ xem dưới 50% video (N3) |
| Trả lời câu hỏi bật lên giữa video | **Không có dấu vết riêng.** Chỉ gián tiếp: `05_tutor_chat` cột `dang_lam_bai` (`chua_lam`, `da_lam`…) và câu nút "Vì sao mình chọn sai câu này?" | `dang_lam_bai`, `lan_hoi_thu_ve_cung_cau` | **Không nói được:** người học chọn đáp án gì, đúng hay sai. Đây là dấu vết thiếu quan trọng nhất để đo "hiểu bài" |
| Hỏi trợ giảng Snoop một câu | `05_tutor_chat`: `kieu = question`, `kenh = video_question` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào, AI trả lời gì, mất bao lâu. **Không nói được:** câu trả lời có giúp hiểu không (không có nút đánh giá) |
| Bạn học AI lên tiếng, mình trả lời | `06_ai_classmate_messages` (lời hiện ra) + `05_tutor_chat` `kieu = reply` | `loi_ai_ma` ↔ `dang_tra_loi_loi_ai_ma`, `agent` | **Nói được:** lời nào hiện ra, ai trả lời. **Có thể nói sai:** 06 do hệ thống sinh khi video chạy. "Có dấu vết 06" không có nghĩa người học đã đọc (16.343 lời hiện ra, chỉ 167 tin trả lời) |
| Bôi đen câu gợi ý trên slide, bấm hỏi | `05_tutor_chat`: câu tự điền "giải thích giúp mình đoạn này trong bài giảng: …" | `cau_hoc_vien_viet` | **Có thể nói sai:** log không phân biệt gõ tay hay dán. 129 tin chép nguyên câu gợi ý mà không có tiền tố, trông như tự viết |
| Mở Sổ hiểu bài, viết một ý, nhờ Snoop nhận xét | `08_notebook_events`: `so_hieu_bai_opened`, `so_hieu_bai_reviewed`; `07_notebook_entries` | `so_y_da_viet`, `lan_nho_nhan_xet`, `hoc_vien_viet`, `snoop_nhan_xet` | **Nói được:** viết gì, nhờ nhận xét mấy lần. **Không nói được:** các bản nháp trước. File 07 chỉ giữ bản cuối |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

> ⏳ Mỗi người chụp một ảnh câu mình hỏi Snoop và câu Snoop trả lời, lưu vào `work/img/` (`snoop-1.png`, `snoop-2.png`, `snoop-3.png`), rồi viết nhận xét bên dưới.

Câu trả lời đó có giúp bạn hiểu không, vì sao:

## Core Action Card (Bước 2)

**Core job của người học:** đến buổi lớp đã nắm được ý chính của bài, để trong lớp có thể hỏi, thảo luận và làm bài thay vì nghe lần đầu.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học · xem bài giảng của một ngày học **và** tự xử lý nó (tự hỏi, trả lời câu hỏi ngược, viết lại ý) · với nội dung ngày học N · **xong** khi đã xem hết ≥ 1 video của ngày N và có ≥ 1 ý tự tạo về ngày N | "Buổi học chủ động": cùng một ngày học có cả xem hết lẫn ý tự tạo (North Star) | "Mở app" hay "mở video" không chứng minh đã nhận bài: 98,7% người mới mở video nhưng chỉ 30% xem hết một video |
| Xem video | Người học · phát video bài giảng · một video của ngày học · **xong** khi phần đã phát (gộp đoạn xem lại) phủ ≥ 90% độ dài | Cặp người × video đạt 90% phủ | `video_opened` không phải xem (40% lượt mở không phát giây nào). `video_ended` có thể có nhờ tua |
| Trợ giảng AI | Người học · tự đặt câu hỏi hoặc trả lời câu hỏi ngược của bạn học AI · về nội dung đang học · **xong** khi người học hỏi tiếp sâu hơn (`hoi_sau`) hoặc nêu ý có lý do (`neu_y_rieng`) | Một tin `hoi_sau` hoặc `neu_y_rieng` sau câu trả lời của AI | "AI đã trả lời" chỉ là output. Gửi tin cũng chưa phải: 40% tin là bấm nút, 17% là chào hỏi hoặc ngoài bài |
| Sổ hiểu bài | Người học · viết lại một ý chính bằng lời mình · một ý của bài · **xong** khi đã nhờ Snoop nhận xét và viết lại theo nhận xét | Ý được viết lại sau nhận xét (`so_lan_nho_nhan_xet` ≥ 2) | Mở tab sổ không phải dùng: 88/113 người mở không viết ý nào |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (xem và tự xử lý bài của một ngày học) thường xảy ra **theo đợt bài mới, vài ngày trong tuần, dồn đầu tuần, và có đợt xem bù trước mốc của khoá**, vì nội dung được mở theo từng ngày học và người học xem ngay sau khi bài mở hoặc xem bù sau. Vì vậy nhịp đo hợp là **tuần học** (≥ 1 ngày học chủ động mỗi tuần), không phải **ngày (DAU)**. Một người vào 2 lần mỗi tuần, đúng đợt bài mới, là người dùng tốt.

**Quan sát từ `04_video_events.csv` và `02_app_sessions.csv`** (script [`scripts/03_n4_n5_rhythm.py`](scripts/03_n4_n5_rhythm.py), lớp `AI20K Level 3-4`, sau khi lọc tài khoản):
- **Nội dung ngày N được xem ngay sau khi mở, rồi có đợt xem bù:**

  | Ngày học | Mở sớm nhất | Trung vị ngày mở |
  |---|---|---|
  | 3 | 10/11 | 12/11 |
  | 6 | 12/11 | 13/11 |
  | 9 | 16/11 | 17/11 |
  | 14 | 25/11 | 27/11 |

  p90 của gần như mọi ngày học rơi vào **26–28/11**: một đợt xem bù lớn. Cùng lúc, ngày 27/11 có 45 người mở Sổ hiểu bài, gấp khoảng 5 lần ngày thường.
- **Theo thứ trong tuần** (người × ngày có hoạt động):

  | T2 | T3 | T4 | T5 | T6 | T7 | CN |
  |---:|---:|---:|---:|---:|---:|---:|
  | 437 | 354 | 300 | 281 | 301 | 192 | 179 |

  Cao nhất đầu tuần, thấp nhất cuối tuần.
- **Khoảng cách giữa hai ngày hoạt động liên tiếp:** trung vị 1 ngày. 66% ≤ 2 ngày, 88% ≤ 7 ngày. Người đang học quay lại trong tuần, nhưng không phải ngày nào cũng vào.
- **Theo giờ:** 37% dấu vết rơi vào 7–12h, 30% vào 13–18h, 23% vào 19–23h, 10% sau nửa đêm.
- **Khớp với điều đoán?** Đúng một phần. Nhịp đi theo đợt bài mới (đầu tuần). Điều không đoán trước là **đợt xem bù cuối tháng** (26–28/11) gom nhiều ngày học vào 2–3 ngày, giống chuẩn bị cho một mốc của khoá. Vì vậy đo theo ngày sẽ thấy "sụt" giữa tuần và "tăng vọt" 27/11, dù người học vẫn theo kịp bài.
