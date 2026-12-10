# YCIEL Option A — pilot 01

**Cập nhật sau khi khóa cohort:** [đối soát cùng văn bản](../../case-studies/same-text-review-comparison-01/README.md) đã dùng lại review S3/S4 lịch sử đúng v2. [Owner handoff](../../case-studies/same-text-review-comparison-01/owner-handoff.md) thay bước panel/audio/reviewer mới bằng OWNER_ONLY_REVIEW. Owner chưa lựa chọn; matched-workflow usefulness chưa đo. Phần dưới và các raw/lock vẫn là hồ sơ cohort đã dừng, không chạy bù.


**STOPPED_INCOMPLETE — 8/15 lượt đã chạy,7 hợp lệ,1 lỗi quote chỉ khác viết hoa;7 lượt chưa mở theo stopping rule.** Đọc [báo cáo kết quả](results.md), [thống kê](analysis.json), [registry](attempt-registry.csv) và [nhận xét biên tập](editorial-observations.md). Giao thức và điểm raw không sửa theo kết quả. Mục tiêu năm lượt mỗi script chưa đạt; human usefulness vẫn NOT_RUN.

- [Giao thức đóng băng](protocol.md), [lock/hash](protocol-lock.json), [input manifest](input-manifest.json).
- [Runner/analyzer](pilot.py), [test scenarios và receipts](evidence/engineering-record.json), [giới hạn bằng chứng test](evidence/test-development.md).
- [Kiểm tra lượt đầu trước khi mở tiếp](evidence/first-run-gate.json).
- [Gói người thật — chưa chạy](human-review/START-HERE.md).

Mỗi thư mục `attempts/YT-EXP-00x-rN/` giữ intent, JSONL, stderr, output nếu có, process receipt và attempt status. Không sửa raw output, không retry hoặc đổi điểm; file kết quả phân tích mới phải dùng tên mới. Chỉ dữ liệu hợp lệ theo contract vào thống kê; usage/time của cả attempt vẫn lưu.

Các phiên CLI mới nhận toàn bộ chỉ dẫn vai trò `ai_engineer` và đầu vào inline, yêu cầu `gpt-6.1-sol/high`. Đây không phải bằng chứng runtime đã chọn một custom agent hoặc danh tính model thực phục vụ. Nếu metadata không có, ghi UNKNOWN. Không có lời hứa về predictive validity, inter-human agreement, human utility hoặc production acceptance.

Thư mục này độc lập với 14 protocol gốc. Không sửa Narrative Lab và không coi pilot nhỏ là đã chạy trọn EXP-001/EXP-003. Không cài dependencies; dùng `/usr/bin/python3` và Codex CLI hiện có. Lệnh tái chạy một attempt cũ bị từ chối để giữ provenance; không chạy lệnh `run` tùy ý sau khi cohort đã dừng mà chưa ghi amendment.
