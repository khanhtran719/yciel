# S4: gói CASH-FIXTURE / D1

Packet SHA-256: `8eb216ffaf61c3c2ed7716a7fd7ffc3a890e7b0fee0a7bb6d9ce38c161838489`.

Áp dụng [skill gốc chụp nguyên byte](contracts/skills/narrative-integrity-audit/SKILL.md).

Kiểm các claim vật chất về số/đơn vị/kỳ, chronology, quyền biết/quyền quyết định, nguồn và simulation. Ghi audit_scope và uninspected; mỗi claim có oracle/applicability, dependencies và correction/recheck. Thiếu oracle trọng yếu => HOLD; chưa làm => NOT_RUN. PASS chỉ trong scope; giả định không xác minh chính nó. Nếu cần ledger helper, dùng quy trình S4 hiện có và giữ output thật; wrapper không chạy helper.

Không sửa packet. Copy template ra ngoài rồi điền kết quả thật. Lưu raw review và receipt thực thi riêng theo README. Hash/ranges là khai báo kiểm tra được, không chứng minh người/agent đã đọc.

## Inputs

- [script](inputs/script.md): 3 dòng; SHA-256 `3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d`; CONTEXT.
- [brief](inputs/brief.md): 1 dòng; SHA-256 `534f003514bffc911fe57981c89cfce204f4030ebd6efd63df617668b3b8832f`; CONTEXT.
- [content_promise](inputs/content_promise.md): 1 dòng; SHA-256 `86c59e000a21e8841b57379556111b7bfcd4ba19b6f4ac7a3486bb63c3f4e44e`; HYPOTHESIS.
- [title](inputs/title.md): 1 dòng; SHA-256 `a25898fb67e9edf04333dc8ffc09606619e4b2d31819da091f5393c2282451b3`; CONTEXT.
- [thumbnail_concept](inputs/thumbnail_concept.md): 1 dòng; SHA-256 `feabc59f58f353a017dfe0f50bdba53580c1774fa6e913fcb352139aa99e7027`; CONTEXT.
- [ledger](inputs/ledger.md): 1 dòng; SHA-256 `2900b2c1accb26e39d39e5cc1bb377eed4fbb84dfb5a22e42ca5f009402ededd`; SIMULATION.

Gói local hỗ trợ bước review/revision/delivery; không tự cấp G3, G4, G5. Nếu context/nguồn chưa đủ, giữ PARTIAL/BLOCKED và giới hạn. Fixture không dùng làm live evidence.
