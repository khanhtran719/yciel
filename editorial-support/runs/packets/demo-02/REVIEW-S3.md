# S3: gói DEMO-CASH-TIMING / fixture-v1

Packet SHA-256: `1887856ab21f92003e74b7ed92df6be865262fe18fd928c78e61d9799ec6e86a`.

Áp dụng [skill gốc chụp nguyên byte](contracts/skills/narrative-editorial-review/SKILL.md).

Đọc toàn script và brief trước; giữ ranges đã đọc. Không nhận điểm cũ hoặc verdict mong muốn. Sau đó mới mở nguồn cần thiết. Nhận xét lời hứa/packaging trong cùng lượt khi có asset. Ghi strengths cần giữ và findings có impact/change/verification/counterevidence. Tự review phải ghi self_review, không đổi tên actor để nhận độc lập.

Không sửa packet. Copy template ra ngoài rồi điền kết quả thật. Lưu raw review và receipt thực thi riêng theo README. Hash/ranges là khai báo kiểm tra được, không chứng minh người/agent đã đọc.

## Inputs

- [script](inputs/script.md): 5 dòng; SHA-256 `703864c6a9f738e78852739c88394f3bf4677eefbb3047d71286b605dab82cd7`; CONTEXT.
- [brief](inputs/brief.md): 2 dòng; SHA-256 `b5c1226eed78d6e364d6fdc404aa34ff5560be42242510547a658167fef77a03`; CONTEXT.
- [oracle](inputs/oracle.md): 5 dòng; SHA-256 `52e24c965229fb1bb676c77496e029da9ec4a5f312e89871a9fd477a721debcb`; SIMULATION.

Gói local hỗ trợ bước review/revision/delivery; không tự cấp G3, G4, G5. Nếu context/nguồn chưa đủ, giữ PARTIAL/BLOCKED và giới hạn. Fixture không dùng làm live evidence.
