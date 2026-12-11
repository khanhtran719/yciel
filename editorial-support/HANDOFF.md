# Bàn giao YCIEL R1

Lớp hỗ trợ vận hành tối thiểu tái dùng S3/S4 và giữ workflow hiện có. Xem [nghiệm thu R1](operations/operational-acceptance.md) và [bằng chứng kiểm chứng](evidence/r1/verification.json). Owner acceptance để bắt đầu live use còn chờ; approval của ba script lịch sử là quyết định riêng.

- [Demo draft D1](evidence/r1/lifecycle-03/runs/reports/draft-report/report.md) → [demo final F1](evidence/r1/lifecycle-03/runs/reports/final-report/report.md): fixture, không reviewer thật. S3 vẫn thuộc D1; S4 thuộc F1. Recheck PASS không tự đóng historical material issue.
- [SOP tuần tự](operations/operating-procedure.md) và [handoff NarrativeLab](operations/narrativelab-handoff.md) giữ quyền dispatch/revision/state/gates tại workflow gốc.
- [Input/reviewer contract](operations/input-contract.md), [output/revision contract](operations/output-contract.md), [checklist lần dùng đầu](operations/first-use-checklist.md), [mẫu quan sát](operations/live-use-observation-template.md).
- [Ghi chú kiểm chứng và giới hạn](evidence/r1/verification-notes.md), [mã wrapper](editorial.py), [test R1](test_r1.py).

Hash/quote/read-scope/receipt kiểm được cơ học; không authenticate reviewer, independence, đúng nghĩa hoặc audience/market outcome. Coordinator kiểm execution thật, applicability và canonical disposition. Không có điểm tổng, tự sinh title hoặc yêu cầu đủ packaging để review script. NarrativeLab giữ G3/G4, owner giữ G5.

Bản 001 vẫn nguyên SHA-256 8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc. [Packet lịch sử](runs/packets/approved-001/REVIEW-S3.md), [demo v1](runs/reports/demo-02/report.md), [record cũ](evidence/verification.json) giữ nguyên; không review lại hoặc chuyển approval. Pilot vẫn STOPPED_INCOMPLETE; chưa có bằng chứng uplift, predictive validity, time saving hoặc ưu thế so với S3/S4.

Dừng tại owner handover. Chỉ dùng cho commission mới sau khi được chấp thuận; không tự bắt đầu FLAGSHIP-018 hoặc phase tiếp theo. Fallback là S3/S4 trực tiếp, không migration/rollback canonical state.
