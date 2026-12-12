# S3: gói draft / D2

Packet SHA-256: `606e329aefae6eaf037c075c38ebf9946d2f92b846cd667a79656cf734788b3a`.

Áp dụng [skill gốc chụp nguyên byte](contracts/skills/narrative-editorial-review/SKILL.md).

Đọc toàn script và brief trước; giữ ranges đã đọc. Không nhận điểm cũ hoặc verdict mong muốn. Sau đó mới mở nguồn cần thiết. Nhận xét lời hứa/packaging trong cùng lượt khi có asset. Ghi strengths cần giữ và findings có impact/change/verification/counterevidence. Tự review phải ghi self_review, không đổi tên actor để nhận độc lập.

Không sửa packet. Copy template ra ngoài rồi điền kết quả thật. Lưu raw review và receipt thực thi riêng theo README. Hash/ranges là khai báo kiểm tra được, không chứng minh người/agent đã đọc.

## Inputs

- [script](inputs/script.md): 445 dòng; SHA-256 `feee1f2ee7357dfe1b7861bf4bcbcfd35d8fef0ffdd66b05b50475ba65c8cc3f`; CONTEXT.
- [brief](inputs/brief.md): 64 dòng; SHA-256 `fc334ece11b283f8d94c4abf24d8a48c644b45fab7d4647033a369f4096c0494`; CONTEXT.
- [content_promise](inputs/content_promise.md): 5 dòng; SHA-256 `d75e6ad242d3c941aa2365ab00fecf549b09ddabc0def597a4f67f174a7099b5`; HYPOTHESIS.
- [title](inputs/title.md): 1 dòng; SHA-256 `f33480cddf432f2fb2e59abf443b95301b1db6bc8989430e5cc1d84e3a523bae`; CONTEXT.
- [research](inputs/research.md): 42 dòng; SHA-256 `7b41c04d551f315edf77a9e8de8d0ff76e460d1a27e252e6920f098d6157c860`; INTERPRETATION.
- [ledger](inputs/ledger.md): 54 dòng; SHA-256 `c84d1b1d125f735fa0a9d11ba6174c8e18366aebcfcc92b299f3b207f61392a6`; SIMULATION.

Gói local hỗ trợ bước review/revision/delivery; không tự cấp G3, G4, G5. Nếu context/nguồn chưa đủ, giữ PARTIAL/BLOCKED và giới hạn. Fixture không dùng làm live evidence.
