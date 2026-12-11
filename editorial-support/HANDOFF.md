# Bàn giao YCIEL — R1 và lần dùng thật tiếp theo

Lớp hỗ trợ vận hành tối thiểu tái dùng S3/S4 và giữ workflow hiện có. Xem [nghiệm thu R1](operations/operational-acceptance.md) và [bằng chứng kiểm chứng](evidence/r1/verification.json). Owner đã ACCEPTED_WITH_LIMITATIONS; cho phép dùng tùy chọn trong một commission thật. Live-use execution và human usefulness vẫn NOT_RUN; approval của ba script lịch sử là quyết định riêng. Xem [đóng release](operations/release-closure.md) và [hướng dẫn R2](operations/r2-handoff.md).

**Cập nhật sau FLAGSHIP-018 — 11/12/2026:** NarrativeLab đã đóng commission tại D2, G1–G5 PASS, stage `accepted`, commit `8221a6384ce17292faa6e991b44767236172bc82`. Xem [hồ sơ nghiệm thu nguồn](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-018/acceptance-d2.md). Commission dùng S3/S4 trực tiếp của NarrativeLab; không có lần YCIEL `prepare → collect → report` cho 018. Việc chuyển lệnh, đọc trạng thái và trình toàn văn từ thread YCIEL không tính là live use. Không chuyển kết quả nghiệm thu kịch bản thành bằng chứng usefulness của YCIEL.

Commission cho lần dùng thật tiếp theo **chưa được chọn**. R2 trong handoff này là lần dùng thật của YCIEL, tách biệt với các phase R2 của FLAGSHIP-018 đã hoàn tất. [Hướng dẫn cập nhật](operations/r2-handoff.md) đề xuất dùng YCIEL khi một commission thực tế tiếp theo có draft cần review, trong chính các lượt S3/S4 hiện có; chưa khởi chạy commission hoặc tạo packet mới.

- [Demo draft D1](evidence/r1/lifecycle-03/runs/reports/draft-report/report.md) → [demo final F1](evidence/r1/lifecycle-03/runs/reports/final-report/report.md): fixture, không reviewer thật. S3 vẫn thuộc D1; S4 thuộc F1. Recheck PASS không tự đóng historical material issue.
- [SOP tuần tự](operations/operating-procedure.md) và [handoff NarrativeLab](operations/narrativelab-handoff.md) giữ quyền dispatch/revision/state/gates tại workflow gốc.
- [Input/reviewer contract](operations/input-contract.md), [output/revision contract](operations/output-contract.md), [checklist lần dùng đầu](operations/first-use-checklist.md), [mẫu quan sát](operations/live-use-observation-template.md).
- [Ghi chú kiểm chứng và giới hạn](evidence/r1/verification-notes.md), [mã wrapper](editorial.py), [test R1](test_r1.py).

Hash/quote/read-scope/receipt kiểm được cơ học; không authenticate reviewer, independence, đúng nghĩa hoặc audience/market outcome. Coordinator kiểm execution thật, applicability và canonical disposition. Không có điểm tổng, tự sinh title hoặc yêu cầu đủ packaging để review script. NarrativeLab giữ G3/G4, owner giữ G5.

Bản 001 vẫn nguyên SHA-256 8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc. [Packet lịch sử](runs/packets/approved-001/REVIEW-S3.md), [demo v1](runs/reports/demo-02/report.md), [record cũ](evidence/verification.json) giữ nguyên; không review lại hoặc chuyển approval. Pilot vẫn STOPPED_INCOMPLETE; chưa có bằng chứng uplift, predictive validity, time saving hoặc ưu thế so với S3/S4.

R1_CLOSED_ACCEPTED_WITH_LIMITATIONS; R2_READY_AWAITING_ACTUAL_COMMISSION_INPUT. Chờ commission tiếp theo được giao và input review thực; không mở lại FLAGSHIP-018 để thử công cụ. Fallback là S3/S4 trực tiếp, không migration/rollback canonical state. Hồ sơ closure/receipts R1 được giữ nguyên theo phạm vi và thời điểm đã ghi; cập nhật handoff này không phải một lượt kiểm chứng kỹ thuật hoặc live execution mới.
