# Quan sát sau lần dùng thật — chưa thực hiện

Mẫu dùng cho commission thực tế tiếp theo được giao và có lựa chọn dùng YCIEL; ID chưa được chọn. FLAGSHIP-018 đã đóng tại D2 bằng S3/S4 trực tiếp của NarrativeLab, chưa dùng YCIEL; không điền hồi tố kết quả 018 vào mẫu này. Xem [handoff hiện hành](r2-handoff.md). Mẫu không khởi chạy commission, thử audio, tuyển người nghe hoặc tạo lỗi có chủ ý. Giữ `NOT_RECORDED`, `NOT_RUN`, `NOT_APPLICABLE` khi thiếu dữ kiện, không điền 0 thay unknown.

|Trường|Giá trị/locator thực tế|
|---|---|
|Project ID; người ghi; ngày; scope|NOT_RECORDED|
|D1/F1 version + hash; packet ID/schema/hash|NOT_RECORDED|
|Reviewer actor/mode và execution reference từng lượt|NOT_RUN|
|Valid supported findings: ID, evidence, người xác nhận|NOT_RECORDED|
|Unsupported findings: ID, căn cứ bác bỏ|NOT_RECORDED|
|Findings nhận sửa: ID, quyết định canonical, thay đổi|NOT_RECORDED|
|Findings từ chối: ID, lý do/counterevidence|NOT_RECORDED|
|Strengths giữ lại và locator trước/sau|NOT_RECORDED|
|Version mismatch thực sự quan sát và cách xử lý|NOT_RECORDED|
|Invalid review packages thực sự nhận|NOT_RECORDED|
|Manual normalization: thao tác, raw reference, thời gian nếu có|NOT_RECORDED|
|Coordination bổ sung: thao tác và nguyên nhân|NOT_RECORDED|
|Actual review calls, reuse/recheck scope|NOT_RECORDED|
|Token/time telemetry: nguồn đo, đơn vị, khoảng thời gian|NOT_RECORDED|
|Owner feedback nếu có, nguyên văn/reference, ngày|NOT_RECORDED|
|Giới hạn: thiếu telemetry, confounder, scope chưa kiểm|NOT_RECORDED|

Tách hai nhận định: **reviewer hữu ích ở đâu** (finding đúng, actionable, giữ strengths) và **wrapper hữu ích ở đâu** (tránh misbinding, giữ raw, giảm/thêm thao tác, làm report dễ đọc). Một final script tốt không chứng minh wrapper hiệu quả. Không có đối chứng phù hợp thì không tính uplift/causal saving/superiority; một commission không đủ kết luận thống kê.

Sau dùng thật chọn một quyết định có lý do/evidence: CONTINUE_OPTIONAL_USE, SIMPLIFY_WORKFLOW, TARGETED_FIX_REQUIRED, KEEP_EXISTING_NARRATIVELAB_WORKFLOW hoặc INCONCLUSIVE. Owner/coordinator quyết định; R1 chưa chọn thay họ. Tối ưu tiếp chỉ theo friction/lỗi quan sát, không tự mở nền tảng dự đoán.
