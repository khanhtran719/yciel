# Acceptance ledger theo phase

Đây là acceptance nội bộ cho chất lượng hồ sơ, không owner acceptance hoặc compliance approval. Mỗi phase có câu hỏi, method, evidence, findings, limits, open questions, decision và status ở bảng này cộng tài liệu chi tiết.

## Phase 00 — Nền khoa học

- Research question: Nền khoa học có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../scientific-research/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: Scoping review31 nguồn/13 đọc sâu; không systematic review hoặc local validation.
- Limitations: API/year/domain transfer; nhiều nguồn narrative metadata-only.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D00 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 01 — API và nguồn

- Research question: API và nguồn có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../data-sources/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: Docs xác nhận capabilities; không authenticated calls.
- Limitations: Credentials, minimal scopes, quota thực, Trends alpha/vendor rights.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D01 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 02 — Quyền và governance

- Research question: Quyền và governance có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../compliance/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: ModeA/B và activity gates; unknown đóng thao tác.
- Limitations: Approval và AI/calibration scope chưa có.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D02 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 03 — Cạnh tranh và sampling

- Research question: Cạnh tranh và sampling có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../competitor-research/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: 12 products; thiết kế30 channels/300 videos.
- Limitations: Chưa thu dataset hoặc thử vendor.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D03 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 04 — Khung đánh giá

- Research question: Khung đánh giá có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../evaluation-framework/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: 58 criteria/7 axes có anchors và gates.
- Limitations: Human calibration/local validity chưa có.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D04 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 05 — Scoring và uncertainty

- Research question: Scoring và uncertainty có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../scoring-model/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: So6models; chọn profile hybrid+abstain.
- Limitations: Chưa fit/statistical accuracy.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D05 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 06 — Skills

- Research question: Skills có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../skill-architecture/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: 31 candidate→6 groups; reuseS3/S4.
- Limitations: Không viết production skills; no dispatched specialists.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D06 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 07 — Thực nghiệm

- Research question: Thực nghiệm có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../experiments/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: 14 protocol hoàn chỉnh;0 runs.
- Limitations: Human/model repeats/owner outcomes/permissions thiếu.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D07 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 08 — Kiến trúc và cost

- Research question: Kiến trúc và cost có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../system-architecture/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: Files/workflow trước; cost assumptions có công thức.
- Limitations: Runtime enforce chưa xây; quote/time saving chưa đo.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D08 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 09 — Report và schema

- Research question: Report và schema có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../report-design/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: Template7 entity/schema/example có bounded evidence.
- Limitations: Full Draft2020-12 validator chưa có trong runtime; limited artifact checks.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D09 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.

## Phase 10 — Khả thi và roadmap

- Research question: Khả thi và roadmap có đủ căn cứ để quyết đầu tư ở phạm vi nào?
- Methodology: đọc nguồn/contract liên quan, so alternatives, map evidence và failure conditions; không thực hiện hành động bị gate.
- Evidence: [thư mục hồ sơ](../implementation-roadmap/), [phase registry](phase-evidence-registry.csv), [retrieval manifest](source-retrieval-manifest.csv).
- Findings: Aconditional/Bconditional/Cresearch/Dno-go.
- Limitations: Independent review và investment approval riêng.
- Open questions: cần evidence nào để bỏ từng giới hạn trên; ai sở hữu grant/data/utility?
- Decision: theo D10 trong [decision log](../decisions/decision-log.md); không tự mở production.
- Acceptance: DESIGN_OR_RESEARCH_COMPLETE_WITH_LIMITATIONS; Phase 07 validation NOT_EXECUTED; Phase 02 operational approval BLOCKED.
