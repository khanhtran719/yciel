# Phase 06 — Skills và phân loại

Câu hỏi: bộ nhỏ nhất tạo được review truy vết mà không nhân model calls? Phương pháp: map 31 tên ứng viên vào 6 trách nhiệm, đọc S1–S4/foundation hiện có, tách review khỏi deterministic check. Evidence: Narrative Lab studio/README, S3 SKILL, rubric; L11–L18.

[Catalog](skill-catalog.csv) chứa đủ contract fields cho từng ứng viên, kế thừa [template](skill-contract-template.md) và schema chung. Tên như hook-effectiveness-test, emotional-impact-test hoặc retention-risk-test vẫn là Review Skill, không phải automated test xác định. Không có Predictive Skill đủ điều kiện kích hoạt.

Deterministic Test chỉ gồm input hash/schema/locator bounds, expiry/purpose authorization ở policy engine, phép tính và reference resolution; semantic factuality là review có oracle nguồn, không chỉ regex. Governance có thể bao gồm policy judgement của người và enforcement xác định; phải ghi hai phần riêng.

S3 gộp cấu trúc/story/hook/pacing/coherence/payoff/engagement hypothesis trong một lượt đọc có shared context; S4 giữ audit riêng. Packaging là phần bổ sung, không đọc lại toàn script cho từng title. Market research tạo một evidence packet được phép dùng lại, không sáu agent tìm cùng query. Calibration tách khỏi review vận hành để tránh tune trên ca vừa chấm.

Acceptance: DESIGN_COMPLETE_WITH_LIMITATIONS. Không viết/install production SKILL.md, không thay skill hiện có. Open: lợi ích từng dimension, token/risk benefit của second judge, quyền market. Quyết định: tái dùng S3/S4 + wrapper evidence/report tối thiểu; mở market sau gate.
