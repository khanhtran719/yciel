# Bàn giao lớp hỗ trợ biên tập tối thiểu

Phạm vi: local YCIEL; tái dùng S3/S4 và giữ workflow Narrative Lab. Bản triển khai mới này chờ chủ sở hữu duyệt cuối. Việc ba kịch bản trước đây đã được duyệt và G5 đã được ghi nhận là hồ sơ khác, được giữ nguyên.

## Xem và dùng

- [Báo cáo minh họa](runs/reports/demo-02/report.md): dữ liệu **fixture** có strengths, finding cần sửa và lỗi thu tiền chiều nhưng hứa trả sáng; report phải hiện BLOCKED_MATERIAL. Không phải review thật của 001.
- [Gói đúng bản 001](runs/packets/approved-001/REVIEW-S3.md): nguyên bytes `B001-v2-YCIEL`, hash `8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc`. Sẵn input và template cho workflow hiện có; [report của wrapper](runs/reports/approved-001-pending/report.md) ghi chưa có review mới, không dùng receipt cũ làm review mới.
- [Cách chạy ba bước](README.md): prepare → giao S3/S4 qua workflow đang có → collect → report. JSON/Markdown luôn đi cùng raw output và envelope execution; invalid attempts được giữ riêng.
- [Mã công cụ](editorial.py), [kiểm tra CLI](test_editorial.py), [kiểm bàn giao](verify_delivery.py), [quyết định kỹ thuật](DESIGN.md), [bằng chứng thực thi](evidence/verification.json).

## Điều công cụ bảo vệ

Bind toàn packet và từng locator bằng hash; không trộn script/brief/nguồn giữa các bản. S3 COMPLETE cần khai full script/brief; evidence phải nằm trong phạm vi đọc. S4 giữ riêng PASS/FAIL/HOLD/NOT_RUN và phân biệt simulation với source/verification. Critical hoặc material uncertainty luôn nổi trên báo cáo. Trạng thái hồ sơ đủ không phải phê duyệt nội dung.

Mọi output tạo mới trong `editorial-support/runs/`; cùng ID không ghi đè, một lần ghi chưa hoàn tất không được nhận là hoàn tất. Narrative Lab chỉ được đọc để snapshot S3/S4/hợp đồng; chương trình không gọi foundation, Git, model hoặc mạng. Chủ sở hữu thread Narrative Lab tiếp tục giữ quyền ghi source/state/gates. Không tạo competing task/chat hoặc commit/push.

## Phạm vi kiểm và giới hạn

18 tests CLI/filesystem, demo fixture end-to-end và readback hồ sơ bàn giao; kết quả/exit và hash revision nằm trong [record hiện hành](evidence/verification.json). [Ghi chú kiểm tra](evidence/verification-notes.md) giữ lỗi định dạng đầu tiên và hai counterexample RED đã sửa. Việc giữ 311 file nghiên cứu cùng ba hash đã duyệt được kiểm riêng bằng readback.

Đây là self-review phần mềm. Hash và read_scope không xác minh tính đúng của nguồn, chất lượng biên tập hoặc identity/independence thực của reviewer. S3/S4 vẫn do người/agent trong workflow hiện có thực hiện; coordinator chịu kiểm nguồn execution. Không có số liệu chứng minh tiết kiệm thời gian hoặc hiệu quả khán giả. Không thay hoặc tự cấp G3–G5, không state import, không production admission.

Quyết định chủ sở hữu cần duyệt: dùng lớp local này cho việc đóng gói/nhận/tổng hợp các lượt biên tập tiếp theo. Sau duyệt, áp dụng vào một công việc thực trong workflow đang có và thu quan sát hữu ích; chưa có căn cứ mở rộng thành nền tảng dự đoán hay thay hệ thống Narrative Lab.
