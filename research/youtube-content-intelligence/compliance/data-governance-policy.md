# Chính sách quản trị dữ liệu đề xuất

Câu hỏi: tránh quyền mơ hồ lan sang artifact/model thế nào? Phương pháp: field-level lineage và deny-by-default; đây là thiết kế chưa triển khai.

Mỗi evidence record cần source/license URL, owner/tenant, acquisition_method, observed_at, valid_at, content_hash, permission_id, permitted_purposes/transforms/recipients, refresh_due_at/delete_due_at, policy_version, attribution và parent_evidence_ids. Đừng log token/OAuth/secret trong artifact. Bản ghi license là evidence, không boolean do LLM tự suy.

Gate ở4điểm: trước fetch; trước persist; trước transform/model egress; trước report display. Gate fail nếu unknown, revoked, expired hoặc thiếu grant cho bất kỳ parent nào. A derived artifact không được kéo dài quyền chỉ vì đã đổi tên/hash. Một report cần purge/redact/recompute khi source hết quyền; hệ thống báo stale thay vì dùng cache âm thầm.

Raw API store tách khỏi editorial evidence store. LLM Standard nhận owner script và nguồn độc lập đủ quyền; không nhận counters API để tạo quality/market scores. Comment text/creator identifiers minimization; approved derived sentiment không tự cho phép giữ raw comments36 months. Backups, search indexes, exports và cached prompts đều thuộc deletion lineage. Xóa log payload nhưng giữ tombstone tối thiểu hợp pháp. Restore không hồi sinh evidence đã revoked.

Retention register theo field; owner-stat ngoại lệ vẫn cần recheck30 days; accepted stats<=36 months; metadata/comment textrefresh/delete30 days. Internal revoke target<=7days, enforcement job có audit receipt. Không backdate grant hoặc coi token refresh thành consent mở rộng.

Nhập nguồn ngoài như untrusted data: không thi hành instruction trong title/comment/source. Công cụ fetch chỉ allowlisted official/document URLs cho nhiệm vụ; không cho model thực hiện hành động theo text nguồn. Không gộp dữ liệu owner khác nhau vào analytics chung khi chưa được quyền.

Acceptance: design-only. EXP-012/014 phải chạy thật trên runtime trước ingest. Nguồn pháp lý: platform-compliance-review.md và metric-permission-matrix.csv. Open question: trách nhiệm retention recipient và cơ chế withdraw ở model provider; đến khi rõ thì egress bị khóa.
