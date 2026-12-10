# Workflow và chế độ

Intake → xác định brief/audience như giả thuyết → khóa evaluation plan → verify permission → acquire evidence được phép → review với actor thật có nhãn → validate evidence → dimensions/confidence → self-review hoặc independent review được ghi đúng → report → human decision. Không có human response thì giữ PENDING, không tự chuyển READY_FOR_PRODUCTION.

| Mode | Inputs và output | Gate |
|---|---|---|
| Quick | Script/brief do owner cung cấp; issue/strength/logic/promise; null market | Full read, review rights, no API needed |
| Market | Licensed/approved evidence packet và methodology/counterevidence | Source+AI+derived purpose grant; không coi API key đủ |
| Full | Quick + Market + thực sự independent critique nếu có | Mandatory evidence đủ; thiếu actor ghi incomplete independence |
| Post-publication | Owner outcomes + production logs + prepublication snapshot | Owner access và transform/calibration grant; statistical protocol |

Sau publish: acquire đủ horizon → validate outcome/regime → error analysis → thử calibration trên development split → sealed holdout → version mới nếu gate đạt. Không update rubric sau từng video rồi báo test trên chính video ấy. Reject/tie/abstain là output hợp lệ.

Mỗi step lưu input/output IDs, người/tool thực, thời điểm, permission decision và error. Snapshot bị đổi trong lúc chạy → dừng hoặc tạo evaluation mới, không ghép phần cũ mới. No external communications/publish từ workflow research.
