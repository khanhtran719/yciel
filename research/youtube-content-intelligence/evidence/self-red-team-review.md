# Tự phản biện — không phải independent red team

Người thực hiện: cùng assistant tổng hợp. Không có subagent hoặc reviewer độc lập thực thi. Không đáp ứng yêu cầu independent acceptance; đây là limitation cần giữ trong quyết định.

| Phản bác mạnh | Evidence/response | Tình trạng |
|---|---|---|
| Hồ sơ dài có thể che chưa chứng minh ích lợi |14 experiments0 runs, human/performance thiếu; recommendation chỉ pilot A | OPEN; utility gate bắt buộc |
| Chỉ tạo reviewer chủ quan đẹp hơn | Anchors/locators giảm mơ hồ nhưng chưa reliability; checklist là baseline | OPEN; không quảng bá precision |
|31paper đủ số nhưng thiếu domain fit |13 FULL_SECTIONS phần lớn methods/judge, transportation chỉ metadata; no Vietnam prospective study trong tập | DISCLOSED; scoping review có giới hạn |
| Chính sách2026 có thể bị đọc rộng | Approval theo use case; training/inference/calibration không tự mở; gate chưa đạt | BLOCKED until exact grant/legal clarification |
| Vendor có API nên đã có license | Tách endpoint availability khỏi downstream AI/commercial rights | UNKNOWN giữ nguyên; no purchase |
| Pilot mới tốt hơn reviewer cũ | Script v1/v2 khác, context exposed, same-assistant self-review | CLAIM REJECTED; chỉ compare passages |
| Rubric mới lặp S3/S4 | Kế thừa existing contracts;31 candidate→6 groups, MVP4responsibilities | Giảm scope; không đổi production |
| Đề xuất threshold/power tùy ý | Gate thresholds ghi là owner candidate; n≈85 là iid planning approximation | Cần prereg/power simulation trước confirmatory |
| Confidence HIGH bị hiểu thành views chắc chắn | HIGH chỉ arithmetic/locator; all audience claims NOT_VALIDATED | Schema disables predictive claims |
| Permission engine mới chỉ nằm trên giấy | EXP-014 NOT_EXECUTED; schema không enforce legal truth | No runtime compliance claim |
| Repo identity drift phá audit | HEAD thay đổi ngoài task; script hashes khớp; snapshot có date/head | Verify hashes cuối; không claim repo immobile |
| Chi phí thấp bỏ quên người | Cost includes human/maintenance/engineering; quotes unknown | Sensitivity trước đầu tư |

Residual risks: search tool unavailable, selected sources may miss counterevidence; policies/docs can change; human sample may not represent audience; comparative quality subjective; independent review absent. Không có kết luận zero risk. Điều có thể đổi quyết định: strong human utility/pass safety → broaden A; licensed market ablation advantage → B; approved prospective holdout edge → nghiên cứu C/D; ngược lại chọn phương án0.
