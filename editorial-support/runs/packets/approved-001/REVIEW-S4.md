# S4: gói 001 / B001-v2-YCIEL

Packet SHA-256: `26757eef47e67e8cb91541ce1153b0e6e5be5b30d5d9fd09d1e9ba7381c97311`.

Áp dụng [skill gốc chụp nguyên byte](contracts/skills/narrative-integrity-audit/SKILL.md).

Kiểm các claim vật chất về số/đơn vị/kỳ, chronology, quyền biết/quyền quyết định, nguồn và simulation. Ghi audit_scope và uninspected; mỗi claim có oracle/applicability, dependencies và correction/recheck. Thiếu oracle trọng yếu => HOLD; chưa làm => NOT_RUN. PASS chỉ trong scope; giả định không xác minh chính nó. Nếu cần ledger helper, dùng quy trình S4 hiện có và giữ output thật; wrapper không chạy helper.

Không sửa packet. Copy template ra ngoài rồi điền kết quả thật. Lưu raw review và receipt thực thi riêng theo README. Hash/ranges là khai báo kiểm tra được, không chứng minh người/agent đã đọc.

## Inputs

- [script](inputs/script.md): 97 dòng; SHA-256 `8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc`; CONTEXT.
- [brief](inputs/brief.md): 11 dòng; SHA-256 `1c5bc33c892466f9636ada9dd9dc66a97c24a7422f14d16a805103b2b35ee132`; CONTEXT.
- [simulation_oracle](inputs/simulation_oracle.md): 1 dòng; SHA-256 `7dc1127bf9ab6a58fa5f79f41d9d869a7996bff9fa0bf14a9238b440525e59a3`; SIMULATION.
- [source_context](inputs/source_context.md): 27 dòng; SHA-256 `d346b4639479700bd910ce980820ac99d3572a0ee3bb60af68886fd125202d04`; SOURCE.

Gói local hỗ trợ bước review/revision/delivery; không tự cấp G3, G4, G5. Nếu context/nguồn chưa đủ, giữ PARTIAL/BLOCKED và giới hạn. Fixture không dùng làm live evidence.
