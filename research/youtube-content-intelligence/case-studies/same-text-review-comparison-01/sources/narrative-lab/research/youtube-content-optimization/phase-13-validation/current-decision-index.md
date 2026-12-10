# Current Decision Index — 13.0 v1.0

Các ID dưới đây là quyết định đọc bằng chứng, không score. Confidence nói về mức chắc của trạng thái/artifact hoặc suy luận hẹp, không xác suất thắng thị trường. SOURCE/INTERPRETATION/HYPOTHESIS/VERIFIED/SIMULATION theo methodology hiện hành.

| ID | Kết luận hiện hành | Evidence và locator | Confidence / counterevidence, limitations | Điều kiện đổi / quyền owner |
|---|---|---|---|---|
| D01 | Master đóng: RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS | [Owner](../owner-decision.md), quyết định tại bab083d | Cao về quyết định được ghi; không chứng nhận production | Chỉ quyết định owner mới thay acceptance; không mở lại trong 13A |
| D02 | B001/B002/C003 CONDITIONAL GO cho validation | [Selection](../rewrites/selection-and-dispositions.md), bảng 3 bộ và disposition | Vừa về editorial judgment; một AI critic/bộ; sáu Minor chưa sửa | Human evidence, integrity contradiction hoặc owner chọn khác; không tự thay baseline |
| D03 | B002 chưa chứng minh cải thiện toàn văn | [31](../rewrites/31-independent-blind-review.md), bảng điểm: A/B002 cùng 86,25/75/75, vector 4/4/3/4/4/4; [B002](../rewrites/script-02/B-targeted.md) C7 L103–107 | Cao về hòa điểm; thấp về lợi ích người nghe. A gọn hơn, B chỉ tách nhịp; mở đầu chung không phải treatment | EXP-HUMAN-001 có input hợp lệ; owner giữ A hoặc pilot hẹp |
| D04 | EXP008 PROMISING_TEXT_ONLY; không uplift người nghe | [008](../experiments/EXP-008/record.md), Kết quả thực thi O3→4, E/I4; [010](../experiments/EXP-010/record.md), integration/transfer | Vừa ở chữ; excerpt khác full script; transfer 003 có trade-off | Người nghe mới phân biệt loại/kỳ tốt hơn mà không mất tự nhiên; không chuyển điểm excerpt thành full score |
| D05 | SUP-EXP-01 NO_COMBINED_SIGNAL; C1 EXPERIMENTAL | [SUP01](../supplement-01/completion-report.md), S06/S07 và Điều kết quả mới làm thay đổi | Cao về kết quả ghi; 2 critic/4 stimuli không là generalization | Nghiên cứu mới riêng nếu owner giao; giữ rubric hiện hành, không rerate |
| D06 | C003 trade-off Q3 so A/B4; title đề xuất khác heading | [31](../rewrites/31-independent-blind-review.md), bảng 003; [selection](../rewrites/selection-and-dispositions.md), S03-01 | Vừa về lựa chọn; theo Vân lâu/đổi năm/thoại có rủi ro; T003-1 HOLD do 2017→2024 chỉ 7 năm | Human chronology/expectation evidence; owner quyết định title. C003 heading “Tấm ảnh Vân gửi thay cho một lời nhờ”; nhãn đề xuất “Chừa chỗ cho một cái tên” |
| D07 | Audience fit UNVERIFIED; demand PARTIALLY_SUPPORTED; performance NOT_ESTABLISHED | [SUP02](../supplement-02/completion-report.md), Điều thay đổi và các gap; [clause](../supplement-02/clause-reconciliation.md), F01–F04 | Cao về thiếu evidence; 67 kênh/209 video, 30 caption/12 timeline không là human validation. 79 titles/11 watchpages/31 pairs→2 eligible, một cặp lặp snapshot | Participant phù hợp, phạm vi export và phản chứng; owner cấp input/authorization; không lấy lựa chọn concept làm CTR |
| D08 | Direct audiovisual 0/30; video `gIJc8EReOm0` chỉ caption scope | [SUP01](../supplement-01/audiovisual-limit.md), giới hạn; [SUP02](../supplement-02/clause-reconciliation.md), F04 | Cao về scope; không được suy giọng/hình/nhạc từ caption | Người có khả năng trực tiếp nghe/xem, media version/hash và timestamps; chưa có ở 13A |
| D09 | P01–P06 là đề xuất; production admission PENDING_OWNER | [34](../system-improvement/34-proposed-system-changes.md), bảng và phần bị loại | Cao về quyền; không quy lỗi model từ một case | Owner quyết định thay đổi có phạm vi riêng;13A không triển khai |

## Checkpoints lịch sử, không dùng như kết luận hiện hành

Manifest/acceptance master trước append còn PENDING_OWNER; quyết định 6322ea4 đã thay riêng acceptance nghiên cứu. Receipt cũ ghi 0 full reviews bị thay về trạng thái bởi 3 review/297 dòng, không được sửa raw. “Multi-method NOT_RUN”, visual NOT_RUN và subscriber 11/67 trong report gốc có bổ sung ở SUP01: NO_COMBINED_SIGNAL, đã kiểm maps, coverage 66/67. 91,3% là công thức quản lý lịch sử `(19+4×0,5)/23`, không tỷ lệ nghiệm thu.

## Oracle 002 — SIMULATION đã định trước

[Financial simulation](../../../projects/YT-EXP-002/financial-simulation.md), ledger; [Dossier 002](../rewrites/script-02/Dossier.md), bảng Tự đối chiếu. Đơn vị triệu VND/một dự án: thứ Sáu 28+80−64−42=2; thứ Hai 300−80=220 về; cuối kỳ 1222−1110=112 trước thuế và chưa tính riêng công quản lý; vốn 120 từ đầu; số dư cuối 232=120+112. Không cộng 2 vào 232 hoặc gọi 120 là lãi. Người nghe không phải nhớ 1222/1110/232 vì narrative không đọc đủ ledger.
