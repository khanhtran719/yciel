# Owner tự review — lộ trình hiện hành của Phase 13

Ngày quyết định: 10/12/2026, Asia/Ho_Chi_Minh. Baseline bàn giao Stage A: `bfcfb076ce073be9caf43928bac7281bc3511e3b`. Bản ghi này bổ sung quyết định mới sau [owner decision tại Stage A](owner-decision.md); không sửa bản đã khóa.

**Cập nhật tiếp nối:** owner đã giao riêng một AI reviewer theo góc nhìn người nghe thị trường. [Báo cáo đã hoàn tất](market-listener-review/report.md); xem chỉ dẫn bổ sung ở cuối trang. Quyết định bỏ nhóm người nghe/audio và quyền lựa chọn cuối của owner giữ nguyên.

## Quyết định của owner

> Skip qua bước nhờ người nghe audio và review đi. Ở đây có mình tôi làm việc review đó thôi.

Áp dụng ngay: **OWNER_ONLY_REVIEW**. Bỏ bước nhờ nhóm người nghe và chấm độc lập khỏi lộ trình hiện tại. Không yêu cầu hai audio, 12 người nghe, cohort concept riêng, allocation hoặc hai coder để owner bắt đầu review. Không mở thêm vòng reviewer. Owner trực tiếp đọc và nhận xét các kịch bản đã có; không có yêu cầu tạo media.

Đây là quyết định đổi cách làm, chưa phải kết quả review kịch bản, nghiệm thu toàn Phase 13 hoặc phê duyệt thay đổi production. Những nhận xét và lựa chọn do owner cung cấp sau này được ghi là **OWNER_EDITORIAL_JUDGMENT**. Owner đã biết các phiên bản và mục tiêu sửa; đây không phải phép đo first-listen hay thử nghiệm A/B với khán giả.

## Trạng thái thay thế kế hoạch thu dữ liệu

| Hạng mục | Quyết định công việc hiện tại | Bằng chứng hiện có |
|---|---|---|
|EXP-HUMAN-001, H03/H04/H06|SKIPPED_BY_OWNER; không cần audio, tuyển người hoặc coder|Audience execution NOT_RUN; chưa chứng minh B002 giúp người nghe hơn A002|
|Concept cohort, H01/H02/H07|Không tổ chức nhóm ngoài trong lộ trình owner-only; owner có thể nhận xét promise trực tiếp|Audience execution NOT_RUN; sở thích owner không là nhu cầu thị trường hoặc CTR|
|Listening 003, H05|Giữ DEFERRED; đọc C003 để quyết định biên tập|Chưa có phép đo chronology/comprehension từ người nghe|
|Owner review 001–003|PENDING_OWNER_REVIEW; có thể bắt đầu ngay từ văn bản|Chưa ghi lựa chọn hoặc phản hồi thay owner|
|Media/Studio|Tùy chọn khi có dữ liệu phù hợp; không chặn owner review|Direct media NOT_RUN; analytics UNKNOWN|
|Independent readiness review trước đây|Giữ raw verdict và disposition; không yêu cầu review mới|Hai Major đã sửa bằng self-verification; chưa independent re-review|

SKIPPED_BY_OWNER là quyết định không thực hiện công việc, không phải kết quả PASS, FAIL hoặc bằng chứng can thiệp không hiệu quả. Các [hypothesis disposition](hypothesis-disposition.csv), [START-HERE cũ](owner-handoff/START-HERE.md), [required inputs cũ](owner-handoff/required-inputs.md), [protocol](protocols/EXP-HUMAN-001.md) và [payload v1](analysis/evaluation-handoff.json) vẫn là snapshot Stage A. Bản ghi này thay thế yêu cầu tuyển người/audio của những tài liệu đó cho lộ trình hiện hành. Nếu chuyển payload v1 cho repository Evaluation, gửi kèm bản ghi này để bên nhận biết các experiment được lên kế hoạch nhưng đã bỏ khỏi đợt làm hiện tại; chưa có export kết quả mới.

## Ba quyết định owner có thể làm trực tiếp

Ưu tiên 002 trước vì khác biệt A/B tập trung ở một đoạn. Đọc bản đầy đủ để xét nhịp câu chuyện, rồi đối chiếu vị trí nêu dưới đây. Có thể lần lượt xử lý từng truyện; không cần đọc đủ chín bản trước khi gửi nhận xét đầu tiên.

| Truyện và bản đề xuất cũ | Vị trí cần cân nhắc | Quyết định cần từ owner |
|---|---|---|
|002 — “Hẹn trả vào thứ Sáu”: [B002](../rewrites/script-02/B-targeted.md), đối chiếu [A002](../rewrites/script-02/A-original.md)|C7, A L103–105 và B L103–107: B tách 112 triệu chênh dự án trước thuế/công quản lý, 120 triệu vốn cũ và 2 triệu số dư chiều thứ Sáu. A/B hòa mọi điểm toàn văn trong review cũ.|B rõ hơn với bạn mà vẫn tự nhiên, hay A gọn và đủ rõ? Giữ A, giữ B, yêu cầu sửa đoạn cụ thể hoặc để sau.|
|001 — “Kiện hàng có hai địa chỉ”: [B001](../rewrites/script-01/B-targeted.md); [A001](../rewrites/script-01/A-original.md), [C001](../rewrites/script-01/C-structural.md) là phương án đối chiếu|B L71–75: đoạn môi trường chen giữa các phép so, câu điều kiện bán lẻ/chốt lô dài. B làm rõ điều kiện; C có điểm narrative cao hơn nhưng làm rõ hai luồng tiền muộn hơn.|Giữ B hay chọn phương án khác? Chỉ rõ đoạn cần rút/gỡ để câu chuyện dễ theo và vẫn đúng điều kiện giao dịch.|
|003 — “Tấm ảnh Vân gửi thay cho một lời nhờ”: [C003](../rewrites/script-03/C-structural.md); [A003](../rewrites/script-03/A-original.md), [B003](../rewrites/script-03/B-targeted.md) là phương án đối chiếu|C đi theo Vân lâu trước tuyến Mai, đổi mốc thời gian và có đoạn thoại dày ở L77. Review cũ: C có Q3, A/B có Q4. Tên đề xuất cho packaging là “Chừa chỗ cho một cái tên”, khác heading đã khóa.|Bạn theo được hai tuyến và chấp nhận nhịp C, hay muốn A/B hoặc sửa một đoạn? Quyết định tên công khai riêng với quyết định bản kịch bản.|

Căn cứ là [selection và dispositions](../rewrites/selection-and-dispositions.md), bảng ba bộ và sáu Minor đã giữ lại, cùng [review toàn văn](../rewrites/31-independent-blind-review.md). Đây là tóm tắt finding cũ, không phải lượt chấm mới hay kết luận thay owner. B001/B002/C003 vẫn là đề xuất có điều kiện cho đến khi owner lựa chọn.

## Ghi nhận phản hồi

Owner chỉ cần gửi mã truyện, bản muốn giữ hoặc đoạn muốn sửa, vị trí và lý do. Phản hồi có thể gửi trực tiếp trong chat. Nếu muốn đánh giá promise, thêm điều bạn mong câu chuyện đem lại và đoạn đã/ chưa đáp ứng; không cần dùng bảng điểm khán giả.

| Truyện | Quyết định owner | Vị trí / lý do do owner cung cấp |
|---|---|---|
|001|PENDING_OWNER_REVIEW|Chưa có|
|002|PENDING_OWNER_REVIEW|Chưa có|
|003|PENDING_OWNER_REVIEW|Chưa có|

Coordinator sẽ append phản hồi thực cùng phiên bản được xem, tách nguyên ý owner khỏi diễn giải/đề xuất xử lý. Không điền phản hồi owner vào participant CSV, không tính tỷ lệ hiểu/nhớ hoặc uplift từ một owner. Nếu owner giao sửa, tạo revision mới có phạm vi theo feedback; giữ nguyên chín baseline, raw review và receipts. Lệnh đổi cách review này chưa chỉ định sửa nội dung kịch bản nào.

Master research vẫn **RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS** tại `bab083d`. Readiness Stage A vẫn đã bàn giao; audience validation không được nâng thành COMPLETED. Hệ thống hiện hành giữ nguyên trong khi chờ quyết định biên tập cụ thể.

## Chỉ dẫn tiếp nối — một AI reviewer tư vấn

Ngày 10/12/2026, sau commit `f76233c`, owner yêu cầu:

> Giao cho 1 reviewer đóng vai trò người nghe thị hiếu trên trị trường đánh giá đi.

Yêu cầu này thay phần “Không mở thêm vòng reviewer” ở trên bằng quyền thực hiện đúng một lượt AI review B001/B002/C003 dưới góc nhìn người nghe giả định, có tham chiếu thị trường. Không khôi phục tuyển người, audio, hai coder hoặc thử nghiệm A/B. Lượt review đã hoàn tất, exit 0; [kết quả và đối soát](market-listener-review/report.md), [raw](market-listener-review/raw-final.json), [receipt](market-listener-review/execution-receipt.json).

Reviewer đề xuất thứ tự B002 → C003 → B001 cho công biên tập. Nhãn bằng chứng **AI_MARKET_LISTENER_REVIEW**, tách khỏi OWNER_EDITORIAL_JUDGMENT và audience evidence. Chưa có phản hồi lựa chọn phiên bản từ owner hoặc lệnh sửa script cụ thể; ba hàng PENDING_OWNER_REVIEW vẫn giữ nguyên. Đây không phải human validation, market winner hoặc production acceptance.
