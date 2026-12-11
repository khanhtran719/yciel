# R1 — phạm vi đã chọn sau audit

Chỉ bốn workstream: (1) v2 coverage/modality + supplement S3/S4; (2) stage-aware report và lifecycle references; (3) báo cáo cho owner + SOP/handoff; (4) deterministic verification, preservation, observation plan và operational acceptance. Không thay ownership/gates, không review lại 001–003 hoặc chạy FLAGSHIP-018.

## Invariants và Test Scenario Matrix

|ID|Invariant / failure|Boundary và oracle độc lập|Check|
|---|---|---|---|
|R1-V|Packet v2 không dùng review v1 hoặc review từ snapshot khác; title/source/ledger/contract đổi thì binding đổi|CLI/filesystem; bytes mẫu + version/hash từ intake; v1 regression và stale checks|unit-integration|
|R1-M|Concept không là visual; ảnh chưa inspect không ASSESSED; thiếu optional packaging không chặn script|Typed input/coverage/asset locator; các level và status trong commission R1.2|unit-integration|
|R1-L|Draft S3 giữ D1, final S4 giữ F1; prior issue/disposition/recheck có origin; không chuyển approval|Hai packet thật + revision refs + negative stale/missing/invalid evidence; S3/S4 contracts|unit-integration, lifecycle-demo|
|R1-R|Owner thấy vấn đề/next action/coverage và material HOLD; không thấy approval do kỹ thuật sinh|Markdown/JSON của fixture có mâu thuẫn; inspect report; origin namespaces không tự merge|unit-integration, lifecycle-demo|
|R1-P|Research, historical approvals/runs/evidence và NarrativeLab quan sát giữ byte|So hash baseline + Git status nguồn; source refs hiện hành; không đọc project commission|preservation-delivery|
|R1-C|Contract v1 tiếp tục kiểm đúng và failure modes cũ không mất|18 tests hiện có + readback sealed bundles trước R1|unit-integration, preservation-delivery|

Kết quả của mỗi check ở record R1; không sửa record cũ để biến thành bằng chứng mới. Không thêm external dependency/network/model. Quality/independence của reviewer, thời gian tiết kiệm, audience/predictive utility vẫn chưa kiểm. Dừng ở acceptance/handover; chủ sở hữu quyết định có bắt đầu dùng thật.
