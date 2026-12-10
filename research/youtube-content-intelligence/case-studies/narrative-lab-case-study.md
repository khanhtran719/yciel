# Practical case study — Narrative Lab / Đời Thừa

**Bổ sung sau snapshot case study:** [đối soát ngày 10/12/2026](same-text-review-comparison-01/README.md) xác nhận đã có review S3/S4 lịch sử trên đúng ba script v2, ngoài reviewer v1 được đọc trong hồ sơ dưới đây. Đây là comparator cùng văn bản, chưa phải đối chứng workflow tương đương. [Owner tự review](same-text-review-comparison-01/owner-handoff.md) là lộ trình hiện hành; lựa chọn vẫn pending. Giữ nguyên quan sát và trạng thái của snapshot dưới đây, không hồi tố thành review độc lập mới.


## Phạm vi và phương pháp

Repo `/Users/trankhanh/MyFolder/narrative-lab`; branch `main`; HEAD kiểm lại `63c794dca947a4e4fdee14dd8851480a21c705cf`; status `## main...origin/main [ahead 7]`. Handoff ghi HEAD `6322ea4…` ahead1; trạng thái hiện tại theo snapshot ở trên, working tree sạch tại kiểm. Có thay đổi ngoài lượt research này; ba hash bản đọc vẫn khớp handoff. Không tuyên bố repo đứng yên xuyên toàn nghiên cứu. Không ghi file, chạy mutation, rewrite hoặc sửa gate ở repo này.

Đọc AGENTS, charter/scope/methodology và studio/S3/rubrics theo phạm vi đã ghi; chọn packet v2 có brief rõ và title/thumbnail bằng chữ. Đọc đầy đủ script0011–101,0021–116,0031–145 bằng output không truncation, rồi khóa [quan sát](pilot-observations-frozen.md) trước khi mở scorecards cũ trong lượt tiếp tục. Biết lịch sử từ context nên không blind. Một assistant đọc, không có reviewer độc lập; không được cấp G3. Xem [snapshot](narrative-lab-snapshot.json).

Câu hỏi pilot: framework có tạo được findings gắn phiên bản, tránh điểm không có evidence và phân biệt nội dung/market/performance không? Bằng chứng này chỉ cho khả năng trình bày một review có căn cứ văn bản; không test reliability/utility hoặc prediction. Không tính thành EXP-001–014 đã chạy.

## Ba bản được đọc

| Script | Hash | Kết quả trong scope |
|---|---|---|
| 001 Kiện hàng có hai địa chỉ | `c5f8b26466d119b7c696bf8a75be25bd22209a6438407df2ed2edac2c0ee1f51` | Phân biệt hai dòng hoàn và chi phí gia tăng; risk thử nghe ở nhánh máy và môi trường |
| 002 Hẹn trả vào thứ Sáu | `6d02ea15e096a433fae1fb6edacb21851f41b802efc6a4ac0766ffaf8f75c4ea` | Hook deadline rõ; tiền tủ có setup/cost; cần thử hiểu các khoản |
| 003 Chừa chỗ cho một cái tên | `6b8a36ba0c444edad18baf4f8672922652b0fe82f3e5ff5db46fbc432fe41126` | Đánh đổi nghề/care cụ thể; risk chuyển mốc và lặp motif cần nghe thật |

Chi tiết: [001](pilot-001.md), [002](pilot-002.md), [003](pilot-003.md). Không total mới; qualitative assessments kèm evidence/counterevidence. Cả ba **RESEARCH_MORE**, không có critical mới được xác nhận trong logic nội bộ đọc; source/legal/production audit chưa đủ để integrity PASS.

## So sánh với phương pháp hiện có

Script Quality v0.1 có8 chiều, CF-01…08, NE và anchors0/25/50/75/100; Narrative Quality có10 chiều, tách total và giữ uncertainty; YouTube rubric9 chiều đã cấm đổi coverage thiếu thành/100. Đây là nền tốt cần giữ. S3 hiện yêu cầu toàn văn, identity, locator và không total; không tạo một S3 mới chỉ để đổi nhãn.

Khoảng trống cần supplement: (1) YouTube anchors dùng mô tả chung cho nhiều construct, nhất là title/thumbnail và chuyển thể; (2) concept chữ có thể bị hiểu lầm là visual readability; (3) demand và competitive originality cần permission/evidence riêng, không brief compliance; (4) chưa có validated mapping sang hành vi; (5) risk script và production chưa có alignment; (6) ordinal weights có thể gợi độ chính xác không có. Chưa chạy human calibration để kết luận rubric mới tốt hơn rubric cũ.

Framework YCIEL bổ sung profile/permissions/confidence/abstention và split packaging thành lời hứa vs ảnh thực. Không bỏ gates, không sửa anchors lịch sử; đề xuất thử incremental trước tạo scoring system mới.

## So sánh với reviewer cũ đúng phiên bản

[Scorecard cũ](/Users/trankhanh/MyFolder/narrative-lab/docs/youtube-content-experiment-round-01-model-rereview-scorecards.md) ngày09/12, baseline393ad4e, đọc final v1: 71/98/119dòng. Narrative60/76.25/80 và YouTube55/66.25/50 trên80 là **điểm lịch sử v1**, không điểm v2, không prediction. Không tái chuẩn hóa/ghi đè.

| Finding v1 | Quan sát v2 có locator | Kết luận giới hạn |
|---|---|---|
| 001 tuyến giày đóng sớm, C5/C6 thành catalog | 45–57 có người hỏi im;71–73 cân chờ2 ngày;77–83 người khác mua | Bất định sale tồn tại xuyên phần giữa; cơ chế textual đã đổi, chưa biết retention tốt hơn |
| 002 nguồn80 triệu xuất hiện ngay lúc giải nút | 23 đặt lịch tủ;69–77 lấy tiền tủ và mất lượt;95 còn lịch muộn | Setup và chi phí có hiện diện; không còn thiếu setup giống v1 trong phạm vi này |
| 003 mở trễ chuyện đi/ở | 7 nêu rẽ2017;9–13 gọi2024;15 hồi2015 | Lời hứa đi/ở vào sớm, nhưng ba mốc vẫn cần nghe thử |
| 003 cảnh giải quyết nhanh và giao quyền quá gọn | 73–79 lỡ hẹn làm Vân bỏ lời nhờ;95–107 cần nhiều đợt bàn giao | Có dư chấn kéo dài; impact vẫn subjective |
| 003 kết về tên/quyền hơi nhiều motif | 125–135 trả bìa;141–145 kết tình bạn qua phần cá | Chức năng ending đổi; không có thang đo cho mức cảm xúc tăng |

Những sửa này cũng được tác giả mô tả trong [handover v2](/Users/trankhanh/MyFolder/narrative-lab/docs/youtube-content-experiment-round-01-revision-02-handover.md); vì vậy không gọi tất cả là phát hiện mới độc lập. Phát hiện mới trong YCIEL là xác nhận chúng trên đúng hash đã đọc và map thành điều kiện evidence/missing-data. Không thể quy khác biệt cho model hoặc framework vì revision/context/actor không kiểm soát.

## Integration và next evidence

Tích hợp external supplement vào S3/S4/coordinator; chưa chỉnh production repository. 001 genre-support blocker lịch sử giữ nguyên; G3/G4/G5 v1 không tự cấp cho v2. Human packet chưa có phản hồi được cung cấp cho phiên này. Cần actor độc lập và owner quyết trước production.

Thử nghe được đề xuất: 001 phân biệt hoàn tiền/hoàn hàng và incremental cost;002 phân biệt tiền mặt/vốn/chênh;003 xác định mốc và giá trị được/mất của từng người. Không outreach, không giả participants, không xuất bản. Khi có data thật và quyền, chạy protocol phù hợp; một video không đủ validation.

Acceptance: **BOUNDED_PILOT_COMPLETED_WITH_LIMITATIONS**. Đã hoàn tất đọc/quan sát/đối chiếu, chưa human acceptance, independent review, empirical validation hoặc predictive claim.

## Giới hạn kiểm repository khi bàn giao

Ở kiểm tra cuối, HEAD đã tiến tiếp và xuất hiện file untracked thuộc research/youtube-content-optimization/phase-13-validation/reviews/. Đây là hoạt động ngoài scope YCIEL; không đọc, sửa, xóa hoặc hoàn tác chúng. Không thể xác nhận whole-repository unchanged. Ba script được chọn vẫn khớp đúng hash; xem receipt cho status tại thời điểm kiểm. Kết luận pilot chỉ bind vào ba artifact đó.
