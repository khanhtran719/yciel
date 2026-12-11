# S4: gói DEMO-CASH-TIMING / fixture-v1

Packet SHA-256: `f602be7959b71946c73b20556f55328135806297458b4a4df8b71935e9b2d29e`.

Áp dụng [skill gốc chụp nguyên byte](contracts/skills/narrative-integrity-audit/SKILL.md).

Kiểm các claim vật chất về số/đơn vị/kỳ, chronology, quyền biết/quyền quyết định, nguồn và simulation. Ghi audit_scope và uninspected; mỗi claim có oracle/applicability, dependencies và correction/recheck. Thiếu oracle trọng yếu => HOLD; chưa làm => NOT_RUN. PASS chỉ trong scope; giả định không xác minh chính nó. Nếu cần ledger helper, dùng quy trình S4 hiện có và giữ output thật; wrapper không chạy helper.

Không sửa packet. Copy template ra ngoài rồi điền kết quả thật. Lưu raw review và receipt thực thi riêng theo README. Hash/ranges là khai báo kiểm tra được, không chứng minh người/agent đã đọc.

## Inputs

- [script](inputs/script.md): 5 dòng; SHA-256 `703864c6a9f738e78852739c88394f3bf4677eefbb3047d71286b605dab82cd7`; CONTEXT.
- [brief](inputs/brief.md): 2 dòng; SHA-256 `b5c1226eed78d6e364d6fdc404aa34ff5560be42242510547a658167fef77a03`; CONTEXT.
- [oracle](inputs/oracle.md): 5 dòng; SHA-256 `52e24c965229fb1bb676c77496e029da9ec4a5f312e89871a9fd477a721debcb`; SIMULATION.

Gói local hỗ trợ bước review/revision/delivery; không tự cấp G3, G4, G5. Nếu context/nguồn chưa đủ, giữ PARTIAL/BLOCKED và giới hạn. Fixture không dùng làm live evidence.
