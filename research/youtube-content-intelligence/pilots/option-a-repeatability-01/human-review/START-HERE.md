# Bước đánh giá của người thật — chưa chạy

**SUPERSEDED_FOR_CURRENT_WORKFLOW — giữ làm lịch sử.** Owner đã chọn OWNER_ONLY_REVIEW và bỏ tuyển người/audio/coder; lượt AI tư vấn được giao riêng đã hoàn tất. Dùng [bản bàn giao mới để so A/B002](../../../case-studies/same-text-review-comparison-01/owner-handoff.md). Các yêu cầu chọn thêm người chấm, nghe Phase13 và mở baseline S3/S4 mới ở dưới không áp dụng như điều kiện hiện hành. [Comparator S3/S4 cùng hash v2 đã có](../../../case-studies/same-text-review-comparison-01/README.md); đối chứng workflow có kiểm soát vẫn chưa chạy. Phiếu cũ giữ trống, không biến thành dữ liệu owner.


Trạng thái: **PREPARED / NOT_RUN**. Không có người tham gia được mời, phản hồi, consent hay điểm số thật. Đây là editorial review; không thay thử nghe Phase13 và không suy CTR/retention.

Owner bước tiếp là chủ dự án: chọn người biên tập có thể đọc đủ ba bản, xác nhận đồng ý tham gia, cách lưu phản hồi, thời hạn giữ và người được xem. Gợi ý hai người chấm độc lập là thiết kế đề xuất, không phải số người đã có; nếu chỉ có một người, ghi đúng giới hạn đó. Không cần cung cấp danh tính thật vào kho nghiên cứu; dùng ID tự chọn khi được đồng ý.

## Gói đọc

- [001 — brief](../inputs/YT-EXP-001/brief.md), [script](../inputs/YT-EXP-001/script.md), [packaging](../inputs/YT-EXP-001/packaging.md).
- [002 — brief](../inputs/YT-EXP-002/brief.md), [script](../inputs/YT-EXP-002/script.md), [packaging](../inputs/YT-EXP-002/packaging.md).
- [003 — brief](../inputs/YT-EXP-003/brief.md), [script](../inputs/YT-EXP-003/script.md), [packaging](../inputs/YT-EXP-003/packaging.md).
- [Rubric dùng chung](../inputs/rubrics/narrative-quality-rubric.md), [phiếu trống](review-form.md), [manifest](../input-manifest.json).

Các bản sao giữ nguyên byte, gồm đường dẫn tương đối của packet gốc. Excerpt, scorecard, ledger và hai rubric bổ sung được sao chép chỉ để người đọc đi theo liên kết, ghi riêng trong [supplemental manifest](supplemental-navigation-manifest.json); chúng không được đưa vào prompt AI hoặc AI input lock. Bản gốc ở `/Users/trankhanh/MyFolder/narrative-lab/docs/youtube-content-experiment-round-01-v2-human-review/`. Không sửa các bản sao frozen chỉ để sửa link.

## Trình tự đề xuất

1. Ghi ID, kinh nghiệm liên quan, những gì đã biết về tác phẩm/AI, thứ tự đọc và thời gian bắt đầu/kết thúc thật. Không xem AI output trước khi khóa đánh giá cá nhân.
2. Đọc đủ script + brief/packaging; chấm N01–N10 theo rubric, locator và counterevidence. Giữ NE; không gộp YouTube scorecard; integrity chưa audit ghi NOT_ASSESSED. Lưu phiếu cá nhân nguyên gốc với thời điểm khóa, không sửa sau thảo luận.
3. Chỉ sau đó đánh giá usefulness của review AI: có đúng, rõ, thực hiện được, làm thay đổi quyết định sửa hay gây tốn công không? Gắn từng judgment vào issue/locator cụ thể, gồm cả lời khuyên sai hoặc bị bỏ sót. Không hỏi chỉ “có thích AI không”.
4. Baseline S3/S4 cần review mới trên chính hash v2 và cùng phạm vi/thời lượng. Reviewer lịch sử chấm v1 không đủ làm đối chứng định lượng. Chưa có baseline tương đương thì kết luận usefulness so với workflow hiện tại là NOT_MEASURED.
5. Nếu thực sự có hai gói review mới tương đương, che nhãn A/B khi có thể, cân bằng thứ tự, ghi người đã biết mapping. Thu thời gian xem/sửa thực và chất lượng sửa do người khác nhận xét. Không coi chênh thời gian do tự báo một lần là hiệu quả causal. Chỉ tổng hợp sau khi khóa phản hồi.

## Quyết định có thể đưa ra

Có thể xác định lời khuyên cần sửa, phạm vi hữu ích và thử nghiệm tiếp. Một pilot nhỏ không xác nhận reliability tổng quát, ROI, nhu cầu thị trường, khả năng nghe hiểu hay hiệu suất YouTube. Nội dung nguyên văn không được sửa hoặc xuất bản tự động.
