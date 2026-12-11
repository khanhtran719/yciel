# R1.1 — các khoảng trống cần xử lý

**Giữ wrapper**, parser strict JSON, immutable outputs, hash/locator/read-scope checks, raw/receipt preservation, 18 tests và toàn bộ research/runs/evidence cũ. Không dispatch hoặc viết NarrativeLab. Record baseline có toàn bộ hash cần bảo vệ và phạm vi nguồn quan sát.

1. **Draft/final:** riêng P1/P2 đã bảo vệ version nhưng chưa đủ vận hành: `synthesize` luôn đòi S3+S4 trên một packet. Giao S3(D1) và S4(F1) đúng quy trình vẫn bị INCOMPLETE, dễ gây gọi lại S3 không cần thiết. Bổ sung stage của packet/report, prior-report reference và disposition snapshot. S3 cũ chỉ hiện trong lịch sử đúng D1; S4 kiểm F1; không chuyển approval hoặc giải phóng canonical findings.
2. **Modality/coverage:** không cần một bộ reviewer mới. Cần contract v2 cho title/concept/ảnh, explicit coverage và field category/reasoning, với supplement dùng trong chính lượt S3/S4. Ảnh chỉ được đánh giá nếu có khai báo visual inspection thật từ reviewer được giao; hashing không đủ. Không có asset giữ NOT_ASSESSED; có ảnh mà chưa inspect giữ VISUAL_ASSESSMENT_NOT_RUN.
3. **Báo cáo:** renderer hiện ưu tiên chi tiết vận chuyển. Cần executive recommendation, mục giữ/sửa, coverage thiếu và next action; bỏ JSON read ranges khỏi phần đầu. Findings giữ origins, không tự merge hoặc chấm số.
4. **Handoff:** SOP/checklist và observation template đủ; không API, migration, database hoặc thêm invocation. NarrativeLab dừng để bàn giao; YCIEL đóng gói; NarrativeLab dispatch reviewer theo lượt; YCIEL thu/tổng hợp; NarrativeLab sửa/recheck/gates; owner nhận final riêng.

Contract mới phải opt-in (`yciel.intake/2`, `yciel.review/2`). Container immutable vẫn `/1`; v2 có metadata rõ `review_contract=2`. V1 snapshots/validation không bị reformat hoặc nâng version ngầm. V1 callers vẫn hoạt động. Thay text dù chỉ formatting vẫn hash mới; không normalize quote tự động.

Rủi ro MEDIUM: local/reversible, không external side effects, nhưng report có thể gây hiểu nhầm scope/approval. Boundary cần thật: file image/text, subprocess CLI, packet/report/receipt liên kết. Thiếu phương thức authenticating actor là giới hạn đã biết, không thêm hệ thống danh tính. Dùng explicit scope, immutable references và canonical-owner warning để giới hạn claim.

Đã có kiểm chứng cho exact quote, line bounds, partial, missing, critical/HOLD, raw tamper, symlink/traversal, exclusive outputs và interrupted folder. Không tăng test count bằng viết lại các test này. Thêm tests cho v2 inputs/coverage, ảnh có/không inspection, stage expectation, origin/disposition/recheck, source contract drift và v1 readback.
