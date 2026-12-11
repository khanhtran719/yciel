# Quy trình tuần tự NarrativeLab ↔ YCIEL

Áp dụng sau khi owner chấp thuận dùng giới hạn. R1 triển khai không tự chạy commission. Chỉ một invocation cho workflow hai lab tại một thời điểm; không dispatch chat/agent song song.

1. **NarrativeLab** hoàn tất research/architecture và draft D1 theo workflow hiện có. Coordinator xác nhận đúng author, full brief/script/hash, scope và permission. Đóng băng D1, bàn giao input tối thiểu theo [input contract](input-contract.md), rồi dừng invocation bên đó.
2. **YCIEL** kiểm task bên NarrativeLab đã dừng/idle. Chạy prepare P1 với intake stage draft_review; check P1 và current contracts. Đóng lượt YCIEL trước khi giao reviewer.
3. **NarrativeLab coordinator** dispatch reviewer S3 độc lập bằng workflow hiện có, trên đúng P1/D1 và canonical skill/standards snapshot. Kèm SUPPLEMENT.md trong cùng lượt để đánh giá lời hứa/title/thumbnail theo asset có thật. Không truyền điểm/verdict mong muốn. Kiểm identity/independence qua execution thật; YCIEL không làm việc này. Dừng khi có raw output, normalized và execution reference.
4. **YCIEL** nhận raw/receipt, collect S3 rồi report draft. Invalid vẫn lưu; sửa normalization ở ID mới từ raw cũ và nêu rõ method, không chế tạo reviewer execution. Evidence quote vẫn phải đúng nguyên văn. Chưa cần S4 ở đây. Bàn giao report và đóng lượt.
5. **NarrativeLab** nhận strengths/findings, quyết định disposition từng issue, giao **tác giả gốc** sửa thành F1, giữ state/G3 và reference chính thức. Khi xong, freeze F1 với hash/version mới và revision snapshot có origin/recheck. Dừng và bàn giao F1.
6. **YCIEL** prepare P2 stage final_integrity bằng bytes F1 và current inputs/contracts; đối soát changed scope. S3 R1 vẫn gắn P1, không gọi lại chỉ để đủ cột báo cáo. Đóng lượt để workflow gốc chạy S4.
7. **NarrativeLab coordinator** dispatch S4 theo workflow hiện có, trên P2/F1 và ledger/nguồn áp dụng, bao gồm recheck material issue/dependencies. Nếu phạm vi sửa cần editorial recheck, coordinator quyết định phạm vi thực tế; không yêu cầu toàn bộ S3 mới chỉ do wrapper. Giữ raw execution và đóng lượt.
8. **YCIEL** collect S4, xuất final report có prior-report/revision, check chain và contracts. Trả package ở [output contract](output-contract.md). Historical material HOLD vẫn hiện để đối soát; không biến PASS claim thành tự resolve. Đóng lượt.
9. **NarrativeLab** kiểm căn cứ và disposition canonical, xử lý unresolved issue và quyết định G4 theo workflow gốc. **Owner** đọc và duyệt đúng F1/hash ở G5 riêng. Approval của D1 hoặc script lịch sử không chuyển sang F1. YCIEL không cập nhật state/gates.

## Lệnh mẫu cho lượt mới

Chạy từ root YCIEL, thay `WORK-*` bằng ID chưa dùng và `/absolute/path/...` bằng file thật. Không chạy minh họa bằng các bản 001–003 đã duyệt.

```sh
python3 editorial-support/editorial.py prepare --intake /absolute/path/draft.intake.json --narrative-lab /Users/trankhanh/MyFolder/narrative-lab --id WORK-P1
python3 editorial-support/editorial.py check --kind packet --id WORK-P1 --source-current /Users/trankhanh/MyFolder/narrative-lab
python3 editorial-support/editorial.py collect --packet WORK-P1 --review /absolute/path/S3.normalized.json --raw /absolute/path/S3.raw.md --receipt /absolute/path/S3.execution.json --id WORK-S3
python3 editorial-support/editorial.py report --packet WORK-P1 --s3 WORK-S3 --id WORK-DRAFT
python3 editorial-support/editorial.py prepare --intake /absolute/path/final.intake.json --narrative-lab /Users/trankhanh/MyFolder/narrative-lab --id WORK-P2
python3 editorial-support/editorial.py collect --packet WORK-P2 --review /absolute/path/S4.normalized.json --raw /absolute/path/S4.raw.md --receipt /absolute/path/S4.execution.json --id WORK-S4
python3 editorial-support/editorial.py report --packet WORK-P2 --s4 WORK-S4 --prior-report WORK-DRAFT --revision /absolute/path/revision.json --id WORK-FINAL
python3 editorial-support/editorial.py check --kind report --id WORK-FINAL --source-current /Users/trankhanh/MyFolder/narrative-lab
```

Nếu current contract drift: dừng dùng snapshot đó cho lượt mới, đọc thay đổi, chuẩn bị packet mới và giao lại scope cần thiết; không sửa packet cũ. Nếu thiếu nguồn/ledger/khả năng vision: reviewer giữ HOLD/PARTIAL/NOT_ASSESSED đúng scope, không bịa dữ liệu để điền đủ.

Nếu YCIEL không phù hợp hoặc không sẵn sàng, NarrativeLab tiếp tục S3/S4 đang có. Không migration hoặc rollback canonical state. Sau lần dùng thật, điền [observation template](live-use-observation-template.md) từ bằng chứng thực, không cố tình gây lỗi để tạo số liệu.
