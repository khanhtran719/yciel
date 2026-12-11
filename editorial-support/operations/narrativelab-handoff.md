# Bàn giao cho coordinator NarrativeLab

**KEEP_CURRENT_SYSTEM.** Đây là tài liệu để owner/coordinator dùng sau duyệt; không phải task dispatch hoặc mở lại Phase 13. Không có API/runtime integration, foundation import hay thay skill/standard/agent bên nguồn.

|Owner|Trách nhiệm|
|---|---|
|NarrativeLab|Research/architecture; script canonical; author assignment; dispatch independent S3/S4; finding disposition; original-author revision; state/G3/G4|
|YCIEL|Prepare snapshots; bảo vệ binding/raw/receipt; kiểm cơ học; advisory report và evidence vận hành cục bộ|
|Project owner|Quyết định dùng YCIEL và scope thay đổi; đọc/duyệt bản cuối G5|

Trước khi chuyển lượt, gửi đủ input ở [input contract](input-contract.md), không gửi cả kho nghiên cứu. Sau collect/report nhận [output contract](output-contract.md): report dễ đọc + packet/review/receipt/hash + limitations và unresolved issues. Reference phải là bản thật, không phải chỉ path đến file đang thay đổi.

Chuỗi bắt buộc: **D1 → P1 → S3 → disposition → tác giả sửa F1 → P2 → S4 → NarrativeLab G4 → owner G5**. [SOP](operating-procedure.md) quy định điểm dừng từng invocation. Không ép chạy lại S3 trên F1 chỉ vì hai review nằm ở hai packet. Thay bytes làm approval cũ không còn áp dụng; canonical reconciliation vẫn ở NarrativeLab.

Đọc [draft fixture](../evidence/r1/lifecycle-03/runs/reports/draft-report/report.md) và [final fixture](../evidence/r1/lifecycle-03/runs/reports/final-report/report.md) để thấy S3 vẫn thuộc D1. Final S4 PASS trong scope vẫn không đóng historical material finding; coordinator kiểm recheck và ghi quyết định tại nguồn. Các fixture không phải review của 001–003 hoặc commission đang chờ.

Fallback: bỏ qua YCIEL và dùng S3/S4 trực tiếp; không có state bên NarrativeLab cần rollback. Bước tiếp theo chỉ sau owner acceptance: hoàn thành [checklist lần dùng đầu](first-use-checklist.md) trên commission được phép. Không tự bắt đầu công việc đó trong R1.
