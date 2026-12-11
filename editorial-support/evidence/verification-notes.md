# Nhật ký kiểm tra có phạm vi

Ngày 11/12/2026, Asia/Ho_Chi_Minh. Implementation và kiểm nội dung là **self-review** của coordinator; không có chuyên gia độc lập/model critic chạy trong nhiệm vụ này.

- Kiểm theo [matrix và quyết định](../DESIGN.md). TDD: tests được viết trước CLI. Không có runtime tiền nhiệm để tái hiện bug baseline; không tạo stub sai để nhận RED.
- Lượt đầu không import được module do ba ký tự newline bị escape sai trong patch. Sửa lỗi định dạng rồi chạy lại; receipt thất bại được giữ trong `checks[].attempts`, không coi là functional RED.
- Suite đầu có 14 tests đạt. Self-review phát hiện thiếu ràng buộc read-scope cho evidence và thiếu hiển thị locator packaging trong Markdown. Thêm hai counterexample, chạy RED: cả hai FAIL trước sửa. [Record lịch sử trước sửa](red-verification-before-fix.json) giữ đúng scope/receipt lúc đó; đây không phải xác nhận revision cuối. Oracle: S4 không được trích nguồn ngoài phạm vi đã khai; người duyệt phải thấy căn cứ packaging.
- Sau sửa, suite 18 tests đạt; thêm kiểm raw-review tamper, byte CRLF và nguồn contract thiếu trước khi ghi. Scope: subprocess CLI thật, filesystem tạm thật, hai process cạnh tranh cùng ID, output dở dang giả lập bằng file thật. Không thử mất điện, filesystem đầy hoặc adversary sửa cả chương trình lẫn manifest.
- [verification.json](verification.json) là record hiện hành. `run` của validator tạo intent/receipt riêng cho từng attempt; `check` xác minh bindings/coverage cơ học. Nội dung stdout/stderr chỉ giữ dòng allowlist; dòng bị lược không được gọi là log đầy đủ.
- [preservation-before.json](preservation-before.json) chụp 311 file nghiên cứu trước thay đổi. `verify_delivery.py` so lại các hash, cả ba script đã duyệt, packet 001, demo và links trực tiếp của tài liệu bàn giao. Nó không đánh giá lại nghiên cứu/nguồn bên ngoài.
- Demo raw và execution envelope đều ghi **fixture**, do [demo.py](../demo.py) tạo; không coi đây là S3/S4 thực thi độc lập. Gói 001 không có lượt review mới. Báo cáo pending ở đây là tình trạng sử dụng wrapper, không hạ/đổi G5 đã có trong Narrative Lab.

Chưa kiểm chứng: authenticity của reviewer/reference, người thật đọc toàn văn, semantic quality, luật/nguồn hiện hành, hiệu quả nghe, CTR/retention/ROI, production admission. Không foundation state import, không gửi lệnh sang thread Narrative Lab, không restart pilot hay sửa historical scores.

Demo attempt 01 bị chặn khi đọc staging qua alias `/var` của macOS: chính sách no-symlink hoạt động, nhưng helper demo chưa resolve temp path do nó tạo. Đã tái hiện với file tạm thật, sửa helper dùng đường dẫn canonical và chạy attempt mới `demo-02`. Giữ packet `demo-01` cùng receipt fail; không ghi đè hoặc retry cùng ID. Đây là lỗi staging của demo, không là kết quả review.
