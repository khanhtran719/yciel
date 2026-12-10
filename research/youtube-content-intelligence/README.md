# YouTube Content Intelligence & Evaluation Lab

**G5 hiện hành:** đã bàn giao sang đúng phiên Narrative Lab và xác nhận **G5 ACCEPTED** cho B001-v2-YCIEL / B002-v2 / C003-v2. [Kết quả bàn giao](decisions/agent-led-editorial-selection-01/narrative-lab-g5-handoff-01/README.md) ghi 14 PASS / 0 FAIL bên nhận và ba hash khớp. Đã commit `f3ff8ff3110506526055d429ef1ce1f101c4e039`; phiên Narrative Lab đã hoàn tất, worktree sạch, chưa push. Foundation import/validator chưa thực hiện.

**Đã được owner duyệt cả ba bản:** [001 / 002 / 003](decisions/agent-led-editorial-selection-01/final-owner-review.md). Quyết định trực tiếp: “Tôi duyệt cả ba bản. Tiếp tục bước tiếp theo đi.” **OWNER_EDITORIAL_ACCEPTANCE** gắn đúng B001-v2-YCIEL / B002-v2 / C003-v2 đã đọc. [Bản ghi duyệt](decisions/agent-led-editorial-selection-01/owner-acceptance-01/owner-acceptance.json) và [gói bàn giao tiếp nhận](decisions/agent-led-editorial-selection-01/owner-acceptance-01/handoff.md) bổ sung bằng chứng mới; giữ nguyên ba script và receipt trước duyệt.

**Cách làm hiện hành:** theo [chỉ dẫn của owner](decisions/agent-led-editorial-selection-01/README.md), assistant tự chọn và biên tập; bước owner duyệt cuối đã hoàn tất. Bản 001 được duyệt ở đây khác bản 001 hiện được ghi bên Narrative Lab; gói bàn giao giữ riêng hai hash và diff để bên nhận đối soát. YCIEL chưa import foundation state hoặc cấp verdict G5, chưa nghiệm thu toàn bộ Phase 13 thay owner.

**Đối soát lịch sử cùng văn bản — 10/12/2026:** đã tìm và kiểm review S3/S4 đúng ba hash v2; [báo cáo và 30 dòng neo](case-studies/same-text-review-comparison-01/README.md) hoàn tất ở mức mô tả. [Bàn giao A/B002 cũ](case-studies/same-text-review-comparison-01/owner-handoff.md) được giữ làm lịch sử, không còn yêu cầu owner lựa chọn trung gian. Không cần tuyển người, audio hoặc review AI mới. Owner đã nhận ba bản biên tập cuối; chưa có bằng chứng YCIEL tốt hơn S3/S4 hoặc đo usefulness. Pilot vẫn STOPPED_INCOMPLETE.


Hồ sơ nghiên cứu khả thi tiếng Việt, ngày 10/12/2026. **CONDITIONAL GO cho pilot hỗ trợ biên tập; NO-GO cho full predictive platform hiện tại.** Dossier gốc chưa chạy validation. Tiếp nối được ủy quyền: [pilot Option A](pilots/option-a-repeatability-01/results.md) đã chạy 8/15 lượt AI,7 hợp lệ,1 lỗi quote khác viết hoa và dừng theo giao thức; human review/usefulness chưa chạy. Không có production implementation hoặc market dataset collection.

Đọc theo thứ tự: [Tóm tắt điều hành](executive-summary.md) → [Quyết định cuối](final-recommendation.md) → [27 câu hỏi](core-questions-and-traceability.md) → [Case study3 script](case-studies/narrative-lab-case-study.md) → [Roadmap](implementation-roadmap/implementation-roadmap.md). [Tiến độ](research-progress.md) và [kiểm tra artifact](evidence/artifact-verification.md) ghi phần xong/chưa chạy.

Hồ sơ phân biệt SOURCE, INTERPRETATION, HYPOTHESIS, VERIFIED trong phạm vi oracle, SIMULATION. Các ví dụ/chi phí/ngưỡng thiết kế không là observed outcomes. Những góc nhìn trong dossier gốc do cùng một assistant thực hiện; không có independent red team/human panel/subagent execution. Tiếp nối pilot có phiên CLI mới, raw receipts và usage riêng, không tương đương human review. Không giả danh validation bằng schema/hash checks.

## Danh mục deliverables


### Phase 00 — Nền khoa học

- [claim-evidence-matrix.csv](scientific-research/claim-evidence-matrix.csv)
- [research-source-registry.csv](scientific-research/research-source-registry.csv)
- [scientific-literature-review.md](scientific-research/scientific-literature-review.md)
- [youtube-platform-knowledge.md](scientific-research/youtube-platform-knowledge.md)

### Phase 01 — API và nguồn

- [api-capability-matrix.csv](data-sources/api-capability-matrix.csv)
- [api-quota-cost-analysis.md](data-sources/api-quota-cost-analysis.md)
- [api-source-catalog.md](data-sources/api-source-catalog.md)
- [data-acquisition-strategy.md](data-sources/data-acquisition-strategy.md)
- [data-availability-matrix.csv](data-sources/data-availability-matrix.csv)
- [third-party-provider-comparison.md](data-sources/third-party-provider-comparison.md)

### Phase 02 — Quyền và governance

- [approved-vs-standard-mode.md](compliance/approved-vs-standard-mode.md)
- [data-governance-policy.md](compliance/data-governance-policy.md)
- [metric-permission-matrix.csv](compliance/metric-permission-matrix.csv)
- [platform-compliance-review.md](compliance/platform-compliance-review.md)

### Phase 03 — Cạnh tranh và sampling

- [benchmark-dataset-design.md](competitor-research/benchmark-dataset-design.md)
- [competitor-product-research.md](competitor-research/competitor-product-research.md)
- [feature-comparison-matrix.csv](competitor-research/feature-comparison-matrix.csv)
- [market-opportunity-assessment.md](competitor-research/market-opportunity-assessment.md)
- [sampling-methodology.md](competitor-research/sampling-methodology.md)

### Phase 04 — Khung đánh giá

- [content-evaluation-framework.md](evaluation-framework/content-evaluation-framework.md)
- [editorial-quality-gates.md](evaluation-framework/editorial-quality-gates.md)
- [rubric-dimension-matrix.csv](evaluation-framework/rubric-dimension-matrix.csv)
- [scoring-anchor-examples.md](evaluation-framework/scoring-anchor-examples.md)
- [scoring-rubric-catalog.md](evaluation-framework/scoring-rubric-catalog.md)

### Phase 05 — Scoring và uncertainty

- [confidence-framework.md](scoring-model/confidence-framework.md)
- [missing-data-strategy.md](scoring-model/missing-data-strategy.md)
- [proposed-scoring-model.md](scoring-model/proposed-scoring-model.md)
- [scoring-limitations.md](scoring-model/scoring-limitations.md)
- [scoring-model-alternatives.md](scoring-model/scoring-model-alternatives.md)

### Phase 06 — Skills

- [agent-role-design.md](skill-architecture/agent-role-design.md)
- [minimum-viable-skillset.md](skill-architecture/minimum-viable-skillset.md)
- [skill-architecture.md](skill-architecture/skill-architecture.md)
- [skill-catalog.csv](skill-architecture/skill-catalog.csv)
- [skill-contract-template.md](skill-architecture/skill-contract-template.md)
- [skill-dependency-map.md](skill-architecture/skill-dependency-map.md)

### Phase 07 — Thực nghiệm

- [acceptance-criteria.md](experiments/acceptance-criteria.md)
- [experiment-master-plan.md](experiments/experiment-master-plan.md)
- [experiment-registry.csv](experiments/experiment-registry.csv)
- [experiment-results.md](experiments/experiment-results.md)
- [scoring-reliability-assessment.md](experiments/scoring-reliability-assessment.md)
- [validation-metrics.md](experiments/validation-metrics.md)

### Phase 08 — Kiến trúc và cost

- [data-model-proposal.md](system-architecture/data-model-proposal.md)
- [evaluation-workflow.md](system-architecture/evaluation-workflow.md)
- [integration-strategy.md](system-architecture/integration-strategy.md)
- [operating-cost-estimation.md](system-architecture/operating-cost-estimation.md)
- [proposed-system-architecture.md](system-architecture/proposed-system-architecture.md)
- [technology-decision-matrix.md](system-architecture/technology-decision-matrix.md)

### Phase 09 — Report và schema

- [decision-framework.md](report-design/decision-framework.md)
- [evaluation-report-template.md](report-design/evaluation-report-template.md)
- [evaluation-result.schema.json](report-design/evaluation-result.schema.json)
- [example-evaluation-report.md](report-design/example-evaluation-report.md)
- [example-evaluation-result.json](report-design/example-evaluation-result.json)

### Phase 10 — Khả thi và roadmap

- [feasibility-assessment.md](implementation-roadmap/feasibility-assessment.md)
- [feature-disposition.md](implementation-roadmap/feature-disposition.md)
- [implementation-roadmap.md](implementation-roadmap/implementation-roadmap.md)

### case-studies

- [narrative-lab-case-study.md](case-studies/narrative-lab-case-study.md)
- [narrative-lab-snapshot.json](case-studies/narrative-lab-snapshot.json)
- [pilot-001.md](case-studies/pilot-001.md)
- [pilot-002.md](case-studies/pilot-002.md)
- [pilot-003.md](case-studies/pilot-003.md)
- [pilot-observations-frozen.md](case-studies/pilot-observations-frozen.md)

### evidence

- [phase-acceptance-ledger.md](evidence/phase-acceptance-ledger.md)
- [phase-evidence-registry.csv](evidence/phase-evidence-registry.csv)
- [research-search-log.md](evidence/research-search-log.md)
- [self-red-team-review.md](evidence/self-red-team-review.md)
- [source-retrieval-manifest.csv](evidence/source-retrieval-manifest.csv)

### decisions

- [decision-log.md](decisions/decision-log.md)

## Tái lập và sử dụng

Giữ exact script hash, rubric/prompt/model runtime thật, source URL/retrieval hash và permission. Full-text nguồn công khai nằm vùng tạm để đọc, không tái phân phối trong hồ sơ. Metadata+hash không bảo đảm trang tương lai giữ nguyên. Mọi API capability/pricing/policy cần recheck trước thực thi. [Research plan](research-plan.md) và [search log](evidence/research-search-log.md) ghi phương pháp, giới hạn tìm kiếm và ID nguồn bị loại.

Không khởi tạo Git trong workspace nghiên cứu trống; không có phase commits. Narrative Lab được đọc cục bộ; toàn output mới nằm ở thư mục này. Review rights theo nhiệm vụ không tự cấp quyền publish/train mọi asset.

## Kiểm tra bàn giao

[Receipt và giới hạn](evidence/artifact-verification.md), [receipt máy đọc](evidence/artifact-verification.json), [script kiểm](evidence/verify_artifacts.py). Full Draft2020-12 validator chưa chạy; Narrative Lab whole-repository unchanged INCONCLUSIVE do concurrent work, ba script hashes vẫn khớp.
