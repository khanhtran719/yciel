# Gói hỗ trợ biên tập

**FIXTURE — minh họa kỹ thuật, không phải review thực.**

**BLOCKED_MATERIAL** · DEMO-CASH-TIMING / fixture-v1

Script SHA-256: `703864c6a9f738e78852739c88394f3bf4677eefbb3047d71286b605dab82cd7`.

**Không thay đổi G3/G4/G5.** Không nhập foundation, không tự cấp quyền xuất bản. REVIEW_PACKAGE_COMPLETE chỉ nói đủ hồ sơ review trong phạm vi khai báo; không xác nhận mọi claim đúng.

## Việc cần xử lý trước

- Cần xử lý bằng chứng/lỗi trọng yếu: S4:C1.

## Phạm vi và người thực hiện

- **S3 COMPLETE / fixture**: synthetic-fixture-generator; execution `demo-02-s3`. [Raw](../../reviews/demo-02-s3/raw.md) · [Normalized](../../reviews/demo-02-s3/normalized.json) · [Receipt](../../reviews/demo-02-s3/execution.json).
  Phạm vi khai báo: \[\{&quot;artifact\_id&quot;: &quot;script&quot;, &quot;start&quot;: 1, &quot;end&quot;: 5\}, \{&quot;artifact\_id&quot;: &quot;brief&quot;, &quot;start&quot;: 1, &quot;end&quot;: 2\}, \{&quot;artifact\_id&quot;: &quot;oracle&quot;, &quot;start&quot;: 1, &quot;end&quot;: 5\}\]
  Disposition của reviewer: Giữ tờ hẹn, sửa logic trả tiền theo timeline rồi kiểm lại bản mới.
  Own-brief: Fixture: vật thể tờ hẹn giữ mạch cảnh; cầu nối tiền cần sửa.
  Packaging: NOT_RUN — Chưa kiểm packaging; không suy audience outcome.
- **S4 COMPLETE / fixture**: synthetic-fixture-generator; execution `demo-02-s4`. [Raw](../../reviews/demo-02-s4/raw.md) · [Normalized](../../reviews/demo-02-s4/normalized.json) · [Receipt](../../reviews/demo-02-s4/execution.json).
  Phạm vi khai báo: \[\{&quot;artifact\_id&quot;: &quot;script&quot;, &quot;start&quot;: 1, &quot;end&quot;: 5\}, \{&quot;artifact\_id&quot;: &quot;brief&quot;, &quot;start&quot;: 1, &quot;end&quot;: 2\}, \{&quot;artifact\_id&quot;: &quot;oracle&quot;, &quot;start&quot;: 1, &quot;end&quot;: 5\}\]
  Disposition của reviewer: Giữ tờ hẹn, sửa logic trả tiền theo timeline rồi kiểm lại bản mới.
  Audit scope: Chỉ chronology khoản thu/chi trong oracle mô phỏng.
  Chưa kiểm: Nguồn thực tế, luật, tính khả thi kinh doanh, quyền quyết định ngoài cảnh này.

## Những điểm cần giữ

- Giữ tờ hẹn ở câu kết: vật thể gắn với nghĩa vụ còn mở. (S3); [script L5–5](../../packets/demo-02/inputs/script.md) · `703864c6a9f7` · “Cửa hàng mở, nhưng tờ hẹn vẫn nằm trước mặt.”

## Findings theo ưu tiên

### S3:F1 · Major

Sự tự tin trả đúng 9 giờ không được chuỗi sự kiện hỗ trợ.

[script L4–4](../../packets/demo-02/inputs/script.md) · `703864c6a9f7` · “Khách sẽ trả 18 triệu lúc 17 giờ, nên bạn bảo đã đủ tiền thanh toán đúng 9 giờ.”

- Tác động: Người đọc nhận một cơ chế phục hồi tiền không hợp lý.
- Đề nghị sửa: Cho nhân vật nhận ra thiếu 2 triệu và xử lý nghĩa vụ trong phạm vi brief.
- Kiểm lại: Đọc lại causal bridge và đối chiếu từng mốc thu/chi.
- Giới hạn/counterevidence: Nhận định viết sẵn cho fixture; không là audience evidence.


## Integrity theo claim

### C1 · FAIL trong phạm vi · SIMULATION

[script L4–4](../../packets/demo-02/inputs/script.md) · `703864c6a9f7` · “Khách sẽ trả 18 triệu lúc 17 giờ, nên bạn bảo đã đủ tiền thanh toán đúng 9 giờ.”

Tại 09:00, 10 - 12 = -2 triệu; 18 triệu đến lúc 17:00 không trả được nghĩa vụ sáng.

Oracle: [oracle L2–5](../../packets/demo-02/inputs/oracle.md) · `52e24c965229` · “Tại 09:00 thiếu 2 triệu vì 10 - 12 = -2; khoản thu 17:00 không có sẵn lúc 09:00.”

Dependencies: script, oracle.

Cần làm: Sửa hoặc bỏ claim đã đủ tiền lúc 9 giờ; không bịa khoản vay để lấp thiếu hụt.

Giới hạn: Chỉ đối chiếu fixture định trước; không kiểm kế toán/pháp lý thực.


## Giới hạn và bước tiếp theo

- Identity/full-read/semantic correctness require coordinator verification.
- No audience, market, CTR, retention, ROI or production validation.
- Fixture được viết sẵn để kiểm transport; không có critic/auditor/model thực thi.
- PACKAGING\_NOT\_ASSESSED: Chưa kiểm packaging; không suy audience outcome.

Coordinator kiểm thực thi thật và chọn giữ/sửa theo brief. Writer sửa ở workflow hiện có; nếu đổi bytes, tạo packet mới và recheck scope liên quan. Chủ sở hữu duyệt bản cuối; thread Narrative Lab giữ quyền cập nhật state/gates. Không dùng báo cáo này làm quyết định tự động.
