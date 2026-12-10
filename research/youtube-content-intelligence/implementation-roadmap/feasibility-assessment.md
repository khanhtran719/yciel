# Phase 10 — Khả thi và lựa chọn đầu tư

Câu hỏi: nên mua/thử/xây tới đâu với evidence hiện có? Tiêu chí: decision utility, quyền/data, maturity/validity, tổng chi phí, vận hành và khả năng dừng. Phương pháp: tổng hợp Phase 00–09, literature, official docs,12 vendor và3 script; không dùng enthusiasm/multiple AI votes làm evidence. Nguồn chính: [literature](../scientific-research/scientific-literature-review.md), [compliance](../compliance/platform-compliance-review.md), [case](../case-studies/narrative-lab-case-study.md), [cost](../system-architecture/operating-cost-estimation.md).

| Tiêu chí | A Standalone review | B Review+market | C Approved analytics+calibration | D Full predictive platform |
|---|---|---|---|---|
| Technical feasibility | Cao cho report bounded; S3/S4 có sẵn | Trung/cao với adapters | Trung; lineage/outcome/permissions khó | Chưa đủ bằng chứng cho product claim |
| Data availability | Script/brief có thật | Public/alpha/vendor tùy scope | Owner series và preproduction snapshot chưa có | Thiếu longitudinal matched dataset |
| Legal feasibility | Private review theo user scope; production rights riêng | Grant/provider/AI terms theo source | Derived-use approval + OAuth + calibration rights | Thừa hưởng mọi gate và redistribution/model issues |
| Research maturity | Content-based editorial có foundation | Proxy demand không là audience truth | Statistical methods có nền nhưng chưa local validation | Chưa xác minh pre-release narrative Việt |
| Predictive validity | Không claim | Chưa chứng minh | Chưa chạy EXP-007/008/011 | Không có |
| Implementation budget assumption | $1,200–4,800 | A+$1,200–6,000 và license | Cumulative$4,800–24,000+ | Cumulative$15,000–72,000+ |
| Token consumption giả định | 12k/3k quick;36k/9k full | Tới60k/12k plus tools | Batch/fitting chủ yếu data/human | Rất chưa rõ; không tuyến tính với quality |
| Complexity implementation | Thấp nếu wrapper hiện có | Trung, adapter/rights drift | Cao lifecycle/statistics | Cao, product+science risk |
| Maintenance | Rubric/runtime drift | Thêm API/vendor/license | Thêm metrics/time regimes/deletion | Thêm model/data/monitoring và claims |
| Risk chính | Subjective review, false positives | Proxy sai, license, persuasive evidence | Leakage/confounding, quyền/calibration | Tự tin sai và sunk cost |
| Expected decision value | Issue triage có trace; chưa đo utility | Có thể thêm topic/cohort context | Có thể học lỗi lịch sử của kênh | Chưa chứng minh vượt baseline |
| Decision | CONDITIONAL GO pilot nhỏ | CONDITIONAL, sau grant+ablation | RESEARCH ONLY; BLOCKED cho triển khai | NO-GO đầu tư xây full hiện tại |

Phương án0: giữ S3/S4+human checklist hiện tại. Đây là đối chứng nghiêm túc: nếu A không giảm thời gian hoặc lỗi, không xây wrapper lớn hơn. Không mua vendor chỉ vì API/MCP có sẵn; so1provider có đúng license với manual permitted workflow trước.

Acceptance: RESEARCH_SYNTHESIS_COMPLETE_WITH_LIMITATIONS. Việc hồ sơ hoàn tất không nghĩa gate triển khai/production đã đạt. Không có independent red team, human panel, empirical validation hoặc approved analytics trong phiên này.
