# S4: gói draft / D1

Packet SHA-256: `4dbc43c0c966b6cb73daa34855d57fd712ba7f99fb91222871da3f324e01026d`.

Áp dụng [skill gốc chụp nguyên byte](contracts/skills/narrative-integrity-audit/SKILL.md).

Kiểm các claim vật chất về số/đơn vị/kỳ, chronology, quyền biết/quyền quyết định, nguồn và simulation. Ghi audit_scope và uninspected; mỗi claim có oracle/applicability, dependencies và correction/recheck. Thiếu oracle trọng yếu => HOLD; chưa làm => NOT_RUN. PASS chỉ trong scope; giả định không xác minh chính nó. Nếu cần ledger helper, dùng quy trình S4 hiện có và giữ output thật; wrapper không chạy helper.

Không sửa packet. Copy template ra ngoài rồi điền kết quả thật. Lưu raw review và receipt thực thi riêng theo README. Hash/ranges là khai báo kiểm tra được, không chứng minh người/agent đã đọc.

## Inputs

- [script](inputs/script.md): 441 dòng; SHA-256 `54dd7b02f993daf57180ac3a6ace356052e8cd36c9fc32df4409573ae63eddbc`; CONTEXT.
- [brief](inputs/brief.md): 64 dòng; SHA-256 `fc334ece11b283f8d94c4abf24d8a48c644b45fab7d4647033a369f4096c0494`; CONTEXT.
- [content_promise](inputs/content_promise.md): 5 dòng; SHA-256 `d75e6ad242d3c941aa2365ab00fecf549b09ddabc0def597a4f67f174a7099b5`; HYPOTHESIS.
- [title](inputs/title.md): 1 dòng; SHA-256 `f33480cddf432f2fb2e59abf443b95301b1db6bc8989430e5cc1d84e3a523bae`; CONTEXT.
- [research](inputs/research.md): 42 dòng; SHA-256 `7b41c04d551f315edf77a9e8de8d0ff76e460d1a27e252e6920f098d6157c860`; INTERPRETATION.
- [ledger](inputs/ledger.md): 54 dòng; SHA-256 `c84d1b1d125f735fa0a9d11ba6174c8e18366aebcfcc92b299f3b207f61392a6`; SIMULATION.

Gói local hỗ trợ bước review/revision/delivery; không tự cấp G3, G4, G5. Nếu context/nguồn chưa đủ, giữ PARTIAL/BLOCKED và giới hạn. Fixture không dùng làm live evidence.
