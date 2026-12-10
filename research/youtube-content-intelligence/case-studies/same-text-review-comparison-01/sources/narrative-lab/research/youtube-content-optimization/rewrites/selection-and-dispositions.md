# Lựa chọn phiên bản và xử lý findings

Coordinator đối chiếu sau khi ba output được khóa, áp dụng [protocol](protocol.md). Đây là đề xuất cho owner review, không thay script hiện hành hay tự nhận G5. Raw reviews và cả chín bản giữ nguyên.

| Bộ | Đề xuất | Lý do theo reviewer và đối chiếu coordinator | Điều đánh đổi / phương án khác |
|---|---|---|---|
| 001 | [B-targeted](script-01/B-targeted.md) · V2510 | B so với A: L75 làm rõ phần thu nhỉnh hơn và điều kiện giao theo lô khi hết hạn. A đã có hạn chờ hai ngày ởL71–73; đây không phải một deadline mới. L7–11 giữ nguyên từ A, là ưu điểm chung của A/B khi đối chiếu C, không phải cải thiện do sửa B. Không lỗi material trong oracle. | C có mở/kết “đúng đôi trong ảnh” giàu nghĩa và Narrative 92,50 so B82,50, nhưng hai luồng tiền đến muộn dưới gói chung. B còn đoạn môi trường xen hai phép so và câu L75 dài. |
| 002 | [B-targeted](script-02/B-targeted.md) · V7335 | L103–107 tách chênh112, vốn120 và ảnh số dư2 thành ba mốc; tiền/niên đại vẫn khớp. Mọi score/vector hòa A; lựa chọn dựa vào lợi ích hẹp có locator. | A gọn hơn; C có cảnh Lợi và cái giá lời hẹn mạnh hơn, Narrative cao hơn, nhưng dồn loại/kỳ tiền ở L89. Không gọi B cải thiện O toàn văn: O cùng3. |
| 003 | [C-structural](script-03/C-structural.md) · V6817 | L5–7 lời nhờ không gửi → L33–35 và L55 cho hai cách hiểu → L89 hỏi đúng hạn và chờ xác nhận; kinh tế/quyền nghề và kết mở vẫn được giữ. | B định vị2024 sớm hơn; C theo Vân lâu trước khi trở về2015 theo Mai, L77 nhiều lượt thoại. Q của C3 thấp hơn A/B4, không có winner theo mọi chiều. |

## Disposition của các bản được chọn

- 001 F01/F02: **ACCEPT_MINOR_FOR_CURRENT_VERSION**. Chỗ môi trường hiện tại tránh ngắt cảnh xuất kho cuối; câu hạn tuy dài vẫn chỉ được điều kiện. Giữ cảnh hỏi thước và quyền từ chối của khách. Kiểm người nghe sau có thể bác bỏ cách đặt này.
- 002 S02-03/S02-04: **ACCEPT_MINOR_FOR_CURRENT_VERSION**. Có giải thích lặp về hai hồ sơ và đoạn ảnh; lợi ích tách kỳ được reviewer ưu tiên nhưng chưa cần sửa thêm để qua gate. Không cắt quyền của Duyên, Hương, Lợi hoặc ván cờ.
- 003 S03-04/S03-05: **ACCEPT_MINOR_FOR_CURRENT_VERSION**. Theo mỗi người dài hơn giúp lần trở lại tin nhắn mang thông tin mới, đổi lại định hướng tuyến/thoại cần kiểm nghe. Không khẳng định sự đánh đổi đã được khán giả chấp nhận.
- 003 S03-01, shared packaging: **RESOLVED_IN_RECOMMENDATION_BY_EXISTING_ALTERNATIVE**. Dùng concept **Chừa chỗ cho một cái tên** đã có tại packaging-common L3. Không dùng concept “Một người về quê, một người ở lại — chín năm sau họ muốn gì?” như nhãn đã qua kiểm. 2015→2024 là9 năm chung hành trình; 2017→2024 chỉ7 năm từ chia tay. Không sửa frozen packet hay raw finding. [Packaging disposition](../packaging-analysis/phase10-packaging-disposition.md).

Sáu Minor về lời kể trên các bản chọn chưa được sửa; việc nhận trade-off là judgment của coordinator, có thể bị red-team/owner phản bác. Không có Major/Critical được reviewer báo để lấy tổng điểm bù. Những đề nghị của bản không chọn được giữ trong raw review, không coi là lỗi đã sửa.

## Oracle và giới hạn

001: 220−120=100 so130 nghìn là thu tăng thêm, không full profit.002: thứ Sáu28+80−64−42=2; thứ Hai220; cuối kỳ1222−1110=112 trước thuế/công chủ, cộng vốn120 thành232.003: hai số dư bộ phận5,7/5,4 không xác định so sánh tiết kiệm; thông tin không gửi không thành thông tin Mai biết.

Chọn script không đồng nghĩa chọn mọi title/thumbnail trong dossier. B001/B002 và C003 được đánh giá trong brief/gói chung; bản khác cùng chủ đề vẫn là phương án hợp lệ cho mục tiêu khác. Không causal attribution cho rewriteC, không đo audience uplift. Final red-team đã hoàn tất; xem [đối soát](../council/final-red-team-disposition.md). Lựa chọn vẫn có điều kiện, không thêm một full-script rater.

## Đính rõ căn cứ so sánh sau RT-05

B001 được ưu tiên so với A theo judgment ở kết quả so định tính và điều kiện chốt lô rõ hơn tạiL75; A vốn có hạn chờ hai ngày, phần mở L7–11 là chung. A002 vốn có cả ba khoản tạiL103–105; B002 chỉ tách cách trình bày thân C7 tạiL103–107. Căn cứ lời hẹn ở mở đầu đã có nguyên văn ở A và không giải thích riêng B hơn A. Mọi điểm/vector A/B002 vẫn hòa. Các ưu điểm chung chỉ dùng khi đối chiếu với phương án có phần mở khác, không được tính là treatment uplift. Raw review và script không sửa.
