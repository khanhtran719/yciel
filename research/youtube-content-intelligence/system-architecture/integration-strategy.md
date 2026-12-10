# Tích hợp Narrative Lab

Tái dùng foundation schema2, S1–S4 và G1–G5. Không thay lịch sử, rubric frozen, production branch hoặc permission của project. Case study hiện lưu hoàn toàn ở research workspace YCIEL.

Đường tích hợp đề xuất khi được phép implementation: external evaluation bundle gồm request, input snapshots, evidence, dimensions/issues, raw review và validation status. Adapter coordinator chỉ nhập finding đúng contract hiện hành; giữ origin report_id/hash. Không viết state trực tiếp, không tự tạo receipt giả hoặc gọi report này là independent_review. S3 không có total score; profile YCIEL là supplement research, không đổi S3 contract.

G3 cần reviewer identity thực và full read; G4 integrity riêng; G5 cần người thật trên revision hiện tại. YT-EXP-001 có genre-support blocker lịch sử trong foundation; không đổi genre để qua gate. Hai bản 002/003 có lịch sử gates khác không áp dụng tự động cho v2.

Migration nhỏ: thử ngoài repo → owner review schema mapping → thêm adapter có compatibility/negative tests → shadow comparison có quyền, không side effects → review human → adopt từng project. Rollback: dừng adapter, dùng workflow hiện có, giữ reports như research; không rollback bằng sửa historical scores. Quyết định hiện tại không ủy quyền các bước implementation này.
