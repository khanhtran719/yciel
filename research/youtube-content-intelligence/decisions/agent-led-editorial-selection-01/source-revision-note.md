# B002-v2 — Hẹn trả vào thứ Sáu

Ngày 10/12/2026, Asia/Ho_Chi_Minh. **Biên tập hoàn tất; PENDING_OWNER_REVIEW.** [Đọc toàn văn](script.md) · [Bản B002 gốc](../../../rewrites/script-02/B-targeted.md) · [Receipt đối soát](verification.json).

Owner đã nói “Oke, triển khai đi” trong ngữ cảnh đề nghị tạo B002-v2, chỉnh C2/C7 theo [một AI reviewer đã hoàn tất](../../market-listener-review/report.md#b002---hẹn-trả-vào-thứ-sáu). [Quyết định tiếp nối](../../owner-review.md#chỉ-dẫn-tiếp-nối--biên-tập-b002-v2) cho phép sửa, chưa phải chọn bản cuối. Revision xuất phát từ HEAD `f0cc40e367c6d2c67022fd4525698742c4662746`; master research vẫn chốt ở `bab083d`, RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS.

Coordinator của phiên hiện tại trực tiếp viết và tự hậu kiểm, dùng S2/S4 repo-local. Không có reviewer mới. Phán đoán AI trước đây chỉ áp dụng cho B002 gốc; không tự chuyển thành đánh giá B002-v2. Đây là chỉnh văn bản có chủ đích, không thử nghiệm tác động với khán giả.

| Phiên bản | SHA-256 |
|---|---|
|B002 gốc|`65795921c25277745f4d10128e49ee673d4f4b6fde9b1384860912642c05119f`|
|B002-v2, script.md|`a470ca3bd367fe49e015948ab7b7d566886c3bc0abf9016d8ed9a44056105b71`|

## Trước / sau

Locator tính từ dòng 1, kể cả dòng trống. Hai đề nghị của reviewer được nhận để biên tập; mức HIGH/MEDIUM là ưu tiên sửa của lượt AI cũ, không severity integrity mới.

| Phạm vi | Trước trong B002 | Sau trong B002-v2 | Giữ lại và đánh đổi |
|---|---|---|---|
|C2 — HIGH|L17–27: sáu đoạn, 501 đơn vị cách trắng. Năng lực nghề, lần đội tan, thương lượng phạm vi, tủ bếp, vốn và xấp phiếu được kể thành các nhịp riêng.|L17–23: bốn đoạn, 290 đơn vị. Gộp năng lực nghề với lý do giữ đội; rút thương lượng và các lần giở phiếu.|Giữ chia chuyến vật liệu/thuê máy, ba người trong bảy, người bỏ đi vì chưa rõ ngày trả, bản phạm vi có Duyên cùng sửa, tiền cũ về đúng hẹn, tủ bếp đặt riêng và hạn thứ Sáu, 600 tiền khách + 120 vốn, nền đã lát đối chiếu phiếu chưa trả. Bỏ chi tiết tiếng kéo thùng, hai tháng đội tản, ngăn kéo và biến động giá cát/thép: bớt sắc thái nghề và thời gian đã sống.|
|C7 — MEDIUM|L103–107: ba đoạn, 165 đơn vị; lần lượt giở quyết toán, mở ứng dụng, mở ảnh thứ Sáu.|L99–101: hai đoạn, 118 đơn vị; trang quyết toán đặt cạnh ảnh số dư hai triệu, bỏ nhịp mở ứng dụng riêng.|Giữ 112 chênh trước thuế/chưa tính riêng công quản lý, 120 vốn cũ nằm trong số dư cuối, 2 tiền còn thứ Sáu và các lần thu/trả ở giữa. 112 và 120 nay ở cùng đoạn: ít khoảng dừng hơn nhưng có thể đòi hỏi đọc kỹ hơn; chưa biết tác động khi nghe.|

Tiêu đề, disclosure, sáu chương C1/C3/C4/C5/C6/C8 và hai đoạn đầu C7 được giữ nguyên từng byte. Không cần sửa tiếp các đoạn phụ thuộc. Đoạn gạch khoản máng tính trùng và quyền nhận việc khác của Lợi vẫn ở L95–97. Không thay baseline trong thí nghiệm, mapping, export hoặc raw review cũ.

**VERIFIED — phép đếm văn bản:** thân truyện 2.920 → 2.662 đơn vị cách trắng, giảm 258 (8,84%). Bỏ tiêu đề, dòng trống và disclosure khi đếm; disclosure nguyên trạng có 29 đơn vị. Dùng cùng giả định của [dossier gốc](../../../rewrites/script-02/Dossier.md#điểm-còn-yếu-và-bàn-giao-lời-kể): 175 đơn vị/phút, nghỉ thêm 10–25%, v2 ước tính 15,21 phút lời thuần hoặc 16,73–19,01 phút có nghỉ. Đây là ước tính, không thời lượng đã đọc/nghe. Ít chữ hơn không xác minh dễ hiểu, hay hơn hoặc tăng retention.

## Hậu kiểm của chính người sửa

Đã đọc toàn bộ bản gốc L1–118 và bản mới L1–112; sau lần đọc toàn bản v2, sửa nhẹ và đọc lại C2 L17–23 để giữ lời giới thiệu Duyên là chủ nhà, việc đặt tủ riêng và tiền công các đợt trước đã trả. Không sửa số hoặc lịch thanh toán. Phán đoán dưới đây là **SELF_REVIEW**, không independent review, không lượt chấm rubric mới. Oracle nội bộ: [brief](../../../../../projects/YT-EXP-002/brief.md), [ledger](../../../../../projects/YT-EXP-002/financial-simulation.md), toàn văn và [CF-01–08](../../../../../benchmarks/script-quality-rubric.md#critical-failures-quyết-định-trước-điểm-tổng).

Đơn vị các phép tính là **triệu VND, một công trình hư cấu năm 2024**. Input là SIMULATION; VERIFIED-arithmetic chỉ kiểm tính nhất quán của mô hình, không xác minh thực tế ngành.

| Kiểm tra | Vị trí v2 và oracle | Kết quả trong phạm vi |
|---|---|---|
|Tiền sáng thứ Năm; CF-02|L7–11,23; ledger L7–10|PASS: 120 vốn + 600 đã thu − 692 đã chi = 28. Các buổi công trước đã trả khác 64 đến hạn; phiếu vật liệu còn 42 không bị coi là đã thanh toán.|
|Hứa / nhận / trả; CF-02/03|L43–53,73–75,87–91,95,101; ledger L10–14|PASS: thứ Năm chỉ hẹn 80; chiều thứ Sáu nhận rồi trả. 28 + 80 − 64 − 42 = 2. 300 − 80 = 220 còn lại về thứ Hai; số dư lúc ấy 222. Không dùng khoản cuối kỳ để trả sớm.|
|Chênh, vốn, tiền mặt; CF-02|L99–101; ledger L15–18|PASS: thu 600 + 80 + 220 + 240 + 82 = 1.222; chi 692 + 64 + 42 + 210 + 102 = 1.110; chênh 112 trước thuế/công chủ. Số dư cuối 232 gồm 120 vốn + 112; 2 chỉ thuộc chiều thứ Sáu. Hai kỳ sau cùng được gộp, không chứng minh số dư thấp nhất từng ngày.|
|Nhân quả và quyền lựa chọn; CF-05/06/07|C2 L17–23 → C3 L27–35, C5 L61–75, C6 L89–91, C7 L95–97|PASS trong tự đọc: nền về phạm vi và tủ bếp còn đủ để đối chiếu mái, hiểu nguồn 80 và mất lượt tủ. Duyên gọi rồi tự đồng ý; Hương giữ hạn nhập hàng; Lợi giữ hẹn với con và công việc đã nhận. Không thêm một nguồn tiền giải cứu.|
|Trình tự và điều nhân vật biết; CF-03|L11,21,27,51–53,75,87–101|PASS trong tự đọc: ký thứ Tư → hạn/chờ thứ Năm → nhận/trả thứ Sáu → sửa thứ Bảy → khoản còn lại thứ Hai → việc khác tháng sau → đối chiếu cuối kỳ. Thứ Năm Tâm chưa thông báo tiền đã về. 16:30 là hẹn chiều thứ Sáu; ảnh trong C7 được gọi đúng thời điểm cũ. Không tự đặt ngày cụ thể cho hai kỳ gộp.|
|Lời hứa và kết|C1 L7–13; C8 L106–112; brief L3–7|Giữ nguyên câu hỏi trả công đúng hạn và hành động đổi cách báo giá/xếp ngày ở cuối. Chưa có hợp đồng mới thắng chắc; lịch của Lợi vẫn ràng buộc lựa chọn. Đây là nhận định biên tập, không bằng chứng phản ứng người nghe.|
|Hư cấu và nguồn; CF-01/04/08|Disclosure L3, C2 L17–23, C7 L99–101; brief/ledger|Không thêm nguồn, quote thực, mức thuế hoặc khẳng định thực tế ngành. Số liệu và điều khoản giữ trong mô hình dựng. Không phát hiện lỗi Critical mới trong phạm vi đã đọc/đối chiếu; không cấp xác nhận pháp lý hay kế toán thực tế.|

[Receipt](verification.json) ghi đối chiếu hash của chín script, 33 reference artifacts, commission và 38 artifact Stage A, phạm vi diff, số học từ ledger, phép đếm và link cục bộ. Các kiểm cơ học không tự chứng minh nhận định văn học trong bảng trên.

## Giới hạn và bước kế tiếp

**INDEPENDENT_REVIEW_OF_V2: NOT_RUN. OWNER_ACCEPTANCE: PENDING_OWNER_REVIEW; G5 PENDING.** Không có chấm lại, audio, panel hoặc audience result. Thử nghiệm người nghe vẫn SKIPPED_BY_OWNER / NOT_RUN. Không sửa production, workflow, agents/skills hoặc push/publish.

Owner có thể đọc [C2](script.md#c2--thứ-đã-được-đặt-xuống-nền) và [C7](script.md#c7--hai-triệu) trong mạch toàn bản để chọn giữ v2 hoặc yêu cầu sửa cụ thể. C003 rồi B001 là thứ tự công việc biên tập đã được đề xuất tiếp theo; lượt này chưa sửa hai bản đó. Không mở lại master research.
