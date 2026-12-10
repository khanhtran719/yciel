# Đọc đối chiếu các nhận xét — chưa đo usefulness của người thật

**Addendum:** [đối chiếu lịch sử cùng v2](../../case-studies/same-text-review-comparison-01/README.md) đã xác nhận phần trùng của những finding dưới đây và những vấn đề cần giữ từ review cũ. Nhận định “chưa có S3/S4 cùng hash” ở cuối trang là snapshot trước khi tìm thấy tài liệu đó. [Bước hiện hành](../../case-studies/same-text-review-comparison-01/owner-handoff.md) là owner trực tiếp lựa chọn; không yêu cầu panel/audio hoặc reviewer mới. Nhận xét và raw trước đây được giữ nguyên, usefulness vẫn chưa đo.


Đây là self-review của coordinator sau khi AI đã khóa từng output, dựa trên toàn văn ba script và các issues nhận được. Không phải reviewer độc lập thứ hai, không mã hóa đầy đủ semantic agreement và không thay đổi điểm/raw output. Các ví dụ dưới dùng lượt đã qua contract; [lượt lỗi](evidence/invalid-output-diagnostic.json) không vào thống kê chính.

## 001 — Kiện hàng có hai địa chỉ

Lượt r1–r4 cùng nêu nhánh môi trường L85–87 chen giữa chốt đơn và xuất kho. Locator đúng: L81 đã xác nhận đơn, L89 mới trở lại lệnh xuất. Có cơ sở thử rút gọn hoặc gắn nhánh này vào chuyển động của kiện hàng. **Phản chứng:** brief hỏi hàng hoàn đi đâu; đoạn này cung cấp trường hợp không bán lại được và giữ giới hạn “tập kết chưa chứng minh tái chế”. Bỏ toàn bộ có thể làm nghèo câu trả lời hoặc mất giới hạn quan trọng. Đề nghị hợp lý là thử phiên bản ngắn hơn rồi kiểm phần nghĩa còn giữ được, chưa phải kết luận phải cắt.

R2/r3 cùng nêu tải số ở L63–65: giá linh kiện 130 nghìn, doanh thu dự kiến 220 nghìn, chi thêm 120 nghìn, phần thu còn100 nghìn và chênh30 nghìn. Con số và vị trí tồn tại trong văn bản; giả thuyết người nghe khó giữ chúng trong trí nhớ chưa được kiểm. Sửa chỉ đổi cách nhóm/nêu tên phương án cần giữ oracle 220−120=100 <130; không nhầm phần thu thêm với lợi nhuận cả giao dịch. R1 ưu tiên câu giải thích cuối L81 thay vì vấn đề số này; r4 chọn N08=100 và không nêu issue ngôn ngữ. Cùng score N08 ở r1–r3 không có nghĩa cùng lời khuyên.

N07 r1 chọn50, r2–r4 chọn75. Cả hai cách đọc dựa vào chi tiết thật, nhưng đặt ngưỡng sắc thái khác nhau. Với thể loại điều tra theo vật thể, không thêm bi kịch/tiểu sử chỉ để nâng điểm cảm xúc. Cần người biên tập phân xử theo brief.

## 002 — Hẹn trả vào thứ Sáu

Lượt hợp lệ r1 nêu L103–105 đổi nhanh giữa khoản chênh cuối công trình, vốn riêng và số dư đúng chiều thứ Sáu. Ba mốc có thật. Đây là đề nghị kiểm khả năng theo dõi khi đọc/nghe, không phát hiện lỗi số học. Duy trì phân biệt 112 triệu chênh trước thuế/chưa tính riêng công quản lý,120 triệu vốn ban đầu và2 triệu tại thời điểm trả; số dư cuối không được coi toàn bộ là lời.

Lời khuyên lược câu cuối L101 (“mỗi người phải có một lý do…”) có cơ sở về giải thích lặp, nhưng đó cũng là câu giữ mong muốn có đội và quyền tự sắp lịch của người thợ. **Phản chứng:** giữ câu có thể giúp người nghe nối trở lại mục tiêu ở L19. Cần người biên tập so hai bản để quyết định, không tự xóa theo điểm AI. Chỉ có một lượt hợp lệ nên không đánh giá được repeatability của script002.

## 003 — Chừa chỗ cho một cái tên

Hai lượt hợp lệ cùng nêu “Hai tháng thử, chốt phạm vi trên tờ phân công” ở L113 là câu nén chủ thể và quan hệ thời gian. Cả hai đề nghị diễn đạt rõ hai bên thỏa thuận phạm vi thử trong hai tháng; đây là một sửa trên chữ có thể xem xét mà không đổi lựa chọn nghề hay đánh đổi của Mai. R1 còn nêu “chỗ mong thử” ở L29; r2 ưu tiên cách nói về lương ở L111. Không tự gọi việc ưu tiên khác nhau là mâu thuẫn.

Hai lượt chọn cùng10 anchor, trong đó chín chiều ở100. Điều này cho thấy trùng điểm trong hai lần gọi cụ thể; đồng thời cần kiểm nguy cơ rubric/model thường dồn về mức cao. Không suy tác phẩm đạt chất lượng gần hoàn hảo, hiệu quả tốt hơn hai thể loại kia, hoặc model đã được calibration.

## So với workflow hiện có

Giá trị có thể thử: reviewer trả lại đoạn có thể kiểm, lời khuyên nhỏ có cơ chế và cách thử; harness giữ raw, phát hiện lỗi quote và không biến NE/invalid thành điểm. Đây là các tính năng đã quan sát, **không phải lợi ích ròng đã được người biên tập xác nhận**.

Baseline v1 lịch sử không tương đương v2. Chưa có review S3/S4 mới cùng hash, thời gian sửa hoặc đánh giá độc lập về bản sửa; do đó chưa thể nói YCIEL tốt hơn, nhanh hơn hay cần thiết hơn workflow hiện tại. [Gói human](human-review/START-HERE.md) chỉ ra cách thu đúng dữ liệu đó; không outreach hoặc tự điền phản hồi. Thử nghe Phase13 đo hiểu nội dung, không tự thay cho usefulness của editorial review.
