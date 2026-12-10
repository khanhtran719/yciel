# C003-v2 — Tấm ảnh Vân gửi thay cho một lời nhờ

Ngày 10/12/2026. **Biên tập hoàn tất; PENDING_OWNER_REVIEW.** [Toàn văn](script.md) · [Bản C003 gốc](../../../rewrites/script-03/C-structural.md) · [Đối soát](verification.json).

Owner nói “Oke, triển khai tiếp di” sau đề nghị làm C003-v2 rồi B001-v2 và bàn giao bộ ba bản sửa. Baseline lượt này: `c49866044f0478658b6d90f483cf1d29d444d8d6`. Coordinator trực tiếp viết/tự kiểm theo S2/S4 đã có; không gọi thêm reviewer. [AI review trước đó](../../market-listener-review/report.md#c003---tấm-ảnh-vân-gửi-thay-cho-một-lời-nhờ) là ý kiến về C003 gốc, không đánh giá v2 hoặc audience evidence.

| Snapshot | SHA-256 |
|---|---|
|C003 gốc|`d37fee317b0c3a02bc0c339c202c4a7b9f1e72000c42e6a0a00f61be697304c9`|
|C003-v2|`9e2f034b3a0b82835973e97e3f59f2c928fb09085fee0c870af3abf80c9a0595`|

## Trước / sau

Locator tính cả dòng trống từ dòng 1; hai bản đều 99 dòng. Chỉ thay bốn đoạn L33,39,49,53. Không đổi tên truyện, cấu trúc hai tuyến, disclosure hoặc đoạn kết.

| Vị trí | Bản gốc → v2 | Chức năng và đánh đổi |
|---|---|---|
|L33; phụ thuộc L5–7,35,55,77|“Giữa năm 2023…” → “Trước tối Vân chỉ gửi Mai tấm ảnh món ăn, cũng giữa năm 2023…”.|Nêu rõ buổi chờ bản tem xảy ra trước buổi chỉ gửi ảnh. Không gộp hai tối, không cho Mai biết lời nhờ chưa gửi. Đánh đổi: nói thẳng quan hệ thời gian sớm hơn; thêm 12 đơn vị cách trắng.|
|L39, đầu tuyến Mai|Lời tìm Mai ở chân cầu thang → “Cuối năm 2015, trước lần chia phòng năm 2017…”, tên Mai và TP.HCM ngay đầu đoạn.|Neo thời gian và người theo dõi trong thân bài, kể cả khi bỏ đọc tiêu đề. Giữ cảnh Mai chờ Vân/bà giáo và cái tên trên bìa; bớt giọng rủ người đọc đi tìm Mai. Không thêm ngày/tháng chưa có.|
|L49,53|262 → 200 đơn vị cách trắng: nén việc kiểm nhãn và lần bàn giao ca.|Giữ bản in khác màn hình, hỏi bản được duyệt, chữ khách cố ý giữ, quyền gọi khách còn ở người khác; phiếu/bảng có ký tắt giúp người sau biết bản được chạy và người cần hỏi. Bỏ một phần diễn giải lần theo giờ lưu và cử chỉ đưa/nhận nhãn. Đây vẫn là hai nấc phát triển nghề, không xóa một nấc.|

Giữ nguyên các đoạn L65–77: lỗi khi Vân đi nhà trẻ, chi phí xe quay lại do tiệm chịu, xác nhận bản được duyệt và người có quyền gửi, thử lại sau ba tuần rồi thêm một đợt mới được giao khách. L81–87 vẫn cho Mai chọn trách nhiệm kỹ thuật với lương tăng ít hơn, Vân nhận thêm việc sau khi thương lượng giờ chăm con. Những đoạn này đổi quyền và quan hệ, nên không rút chỉ vì cùng nhắc “bản duyệt”.

**VERIFIED — phép đếm:** thân truyện 3.607 → 3.554 đơn vị cách trắng, giảm 53 (1,47%). Bỏ heading, dòng trống và disclosure 32 đơn vị. Theo giả định cũ 175 đơn vị/phút cộng nghỉ 10–25%, v2 khoảng 22,34–25,39 phút; không phải thời lượng đo hoặc chứng minh dễ theo hơn. Mục tiêu chính là định hướng, không đạt một tỷ lệ cắt chữ.

## Tự đối soát và giới hạn

Đã đọc toàn văn gốc và v2 L1–99, [brief](../../../../../projects/YT-EXP-003/brief.md), [dossier](../../../rewrites/script-03/Dossier.md) và [sổ mô phỏng](../../../../../projects/YT-EXP-003/financial-simulation.md). **SELF_REVIEW**, không chấm điểm rubric mới, không cấp G3/G5. Các phép tính là VERIFIED-arithmetic trên SIMULATION; nhận định nhân quả là hậu kiểm của chính người sửa.

| Phạm vi | Oracle / locator | Kết quả |
|---|---|---|
|Thứ tự xảy ra và quyền biết|v2 L5–7,11,33–39,45,55,77,89; dossier “Chronology và quyền biết”|PASS trong tự đọc: 2015 chung tiệm → 2017 chia phòng → giữa 2023 lỡ giờ xem tem → một tối sau chỉ gửi ảnh. L39 là lần lùi về đời Mai; L55 quay lại cùng sự kiện L33. Mai chỉ biết lời nhờ đã gửi; L77 mới có trao đổi đủ giờ giao và cuộc kiểm bị kéo dài.|
|Năng lực và quyền quyết định|L49,53 → L59,67–77,81–83|PASS trong tự đọc: giỏi sửa file không tự cho biết khách đã duyệt bản nào; ký bàn giao không tự thành quyền dừng lô. Mỗi bước trao quyền và trách nhiệm vẫn có trong truyện; người mới tự nói/giao việc.|
|Tiền và việc nhà|L15,51,85 nguyên byte; ledger L7–13|PASS trong phạm vi mô hình: 7,2 − 1,5 = 5,7; 6,0 − 0,6 = 5,4 là hai số dư bộ phận khác rổ, không xếp hạng tiết kiệm. Mai: 6,5 − khoảng 2 − 1 = khoảng 3,5 trước chi khác. Vân làm muộn hai chiều, chồng đổi một, một chiều trả thêm tiền chung; không bịa đơn giá hay thu nhập ròng.|
|Lời hứa, quan hệ và kết|L5–7,41–43,77,89–99 nguyên byte; brief L3–9|Giữ ảnh thay lời nhờ ở mở đầu, đơn sổ có giá/giờ/xác nhận ở cuối, ký ức cái tên và bữa cá. Hai người có lựa chọn riêng; không quy Mai vô tâm hoặc Vân thắng vì về quê. Đây là nhận định biên tập, chưa có người nghe xác nhận.|
|Fact / fiction và lỗi critical|Disclosure L3; bốn đoạn sửa; CF-01–08 của rubric hiện hành|Không thêm nguồn hay claim lương thị trường, tiêu chuẩn mã hoặc kết luận địa phương nào tốt hơn. Không phát hiện lỗi Critical mới trong phạm vi đã đọc/đối chiếu. Giới hạn nguồn của dossier vẫn giữ nguyên.|

Receipt ghi đối chiếu baseline, số dòng thay đổi, phép đếm và snapshot oracle; chúng không tự xác minh chất lượng văn học. Những rủi ro còn lại: Vân vẫn đi trước khá lâu; cùng tối lỡ giờ vẫn xuất hiện từ hai phía rồi được bàn lại; mất một ít sắc thái thao tác nghề. Chưa biết người nghe thật đánh đổi thế nào.

**INDEPENDENT_REVIEW_OF_V2: NOT_RUN. OWNER_ACCEPTANCE: PENDING_OWNER_REVIEW; G5 PENDING.** Audio/nhóm người nghe vẫn SKIPPED_BY_OWNER / NOT_RUN. Master research giữ tại `bab083d`; không thay baseline, raw review, B002-v2, agents/skills hoặc workflow.
