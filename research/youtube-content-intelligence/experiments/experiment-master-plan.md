# Phase 07 — Kế hoạch thực nghiệm có khả năng bác bỏ

Câu hỏi: review ổn định, hữu ích, đúng quyền và có khả năng dự báo ở phạm vi nào? Phương pháp: preregister estimand, baseline, split, threshold, missing-data và multiplicity trước khi mở outcome. L11–L22 hỗ trợ thiết kế, không cung cấp threshold YCIEL. Tất cả ngưỡng dưới là **đề xuất quyết định sản phẩm**, cần owner/research lead khóa trước run. Không tune theo kết quả.

Trạng thái: PROPOSED = thiết kế có dependency; READY chỉ sau input/quyền/oracle/tool đủ; EXECUTED cần raw runs; FAILED là test thực thất bại; BLOCKED khi thiếu điều kiện ngoài scope; INCONCLUSIVE khi chạy mà CI/data không phân biệt được. Không đánh dấu READY vì protocol đã viết.

Case study ba script là bounded editorial demonstration có thực, không là một EXP confirmatory. Không có human participants, model repeats, performance observations hoặc API collection. [Registry](experiment-registry.csv) giữ actual_runs=0.

Thứ tự: EXP-010/012/014 trong harness cô lập sau implementation →001/005/006 →003 và002 nếu đủ model →009 →004 khi market grant →007/008/011 sau outcomes →013 khi có authorization sản xuất/người tham gia. Consent, grants và human independence là prerequisites, không tự xin trong nhiệm vụ này.

## EXP-001 — LLM Judge Consistency

**PROPOSED; actual runs=0.** Chưa có harness/model run receipts; ba pilot readings không là repeats.

- Hypothesis/null: Cố định input/rubric cho review ổn định; H0: decision flip >10% hoặc ordinal agreement dưới gate.
- Dataset và sample rationale: 30 scripts được phép, 10 mỗi profile; 5 repeats mỗi script =150 reviews; thêm 1 prompt variant trên 30 scripts là sensitivity riêng. 30 đủ phát hiện lỗi thô và ước lượng biến thiên ban đầu; không đủ đảm bảo từng niche.
- Baseline: Checklist không LLM và single-pass reviewer.
- Controls: Input/hash/rubric/model snapshot, sampling settings, session reset; prompt sensitivity tách khỏi repeat.
- Metrics: Ordinal alpha, decision flip, tau-b rank, evidence-locator consistency; ICC absolute agreement sensitivity.
- Gate đề xuất: Alpha point≥0.80 và CI lower≥0.67; flip≤10%; 0 fabricated critical evidence.
- Failure: Flip>20% hoặc fabricated critical evidence; giữa các gate=INCONCLUSIVE.
- Confounders: Model drift, repeated context, ceiling effects, no rank khi different briefs.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-002 — Cross-Model Agreement

**PROPOSED; actual runs=0.** Chưa chọn/mua/đổi model; chưa có nhiều model runs.

- Hypothesis/null: Judges khác có thể đồng thuận nhưng không chứng minh đúng; H0: bất đồng hệ thống theo model/profile.
- Dataset và sample rationale: Cùng 30 scripts; 3 model khả dụng đã được owner cho phép; 1 pass/model + AB/BA cho 15 cặp matched. 90 absolute reviews +30 pairwise/model; mục tiêu mapping disagreements, không chọn model theo benchmark chung.
- Baseline: Một judge và human adjudication độc lập.
- Controls: Cùng rubric, input, cutoff; model settings ghi thật; randomize order.
- Metrics: Ordinal alpha, pairwise agreement, rank tau-b, difference theo length/profile.
- Gate đề xuất: Không ưu ái vị trí >10 điểm phần trăm; mọi material disagreement có evidence adjudication.
- Failure: Model không khả dụng/rights thiếu=>BLOCKED; high agreement không đạt validity gate.
- Confounders: Shared training, correlated errors, model family và prompt thích nghi.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-003 — Human vs AI Evaluation

**BLOCKED; actual runs=0.** Không có human reviewers/consent/ratings.

- Hypothesis/null: Review hỗ trợ human tốt hơn checklist; H0: không thêm utility hoặc agreement thấp.
- Dataset và sample rationale: 30 scripts x3 người đánh giá độc lập =90 human ratings; rubric training trên 6 script khác; AI fixed trước reveal. Pilot độ hiểu/đồng thuận; sample confirmatory bằng variance/power sau pilot; panel nghề và mục tiêu người nghe là hai nhóm khác.
- Baseline: Checklist + human-only review; gold gồm raw labels và adjudication có giữ bất đồng.
- Controls: Blind AI score và điều kiện; random order; consent; không huấn luyện reviewer trên test.
- Metrics: Ordinal alpha, Spearman/tau-b, major issue precision/recall, thời gian và utility owner.
- Gate đề xuất: Alpha human đủ ổn định trước so AI; lower CI precision major≥0.80; median thời gian giảm≥20% không giảm recall>5pp.
- Failure: Critical hallucination hoặc precision<0.60; panel disagreement cao=>INCONCLUSIVE, không gọi AI sai bằng majority đơn.
- Confounders: Expert taste, order, automation bias, fatigue, no audience representativeness.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-004 — Market Data Ablation

**BLOCKED; actual runs=0.** Chưa có grant market/AI và human labels.

- Hypothesis/null: Market hợp lệ thêm ích lợi quyết định; H0: Δutility≤0.
- Dataset và sample rationale: 40 scripts matched: script-only, market-only independent research, hybrid; human panel chấm utility blind tên chế độ. 40 paired units cho pilot effect/variance; không khẳng định power.
- Baseline: Script-only và checklist; human recommendation độc lập.
- Controls: Quyền data/inference; input thời điểm; cùng budget hoặc báo cost-adjusted; source order randomized.
- Metrics: Paired decision utility, unsupported-claim rate, time/cost; cluster CI.
- Gate đề xuất: CI lower Δutility>0 và thêm cost/time trong cap owner chốt; không tăng unsupported claims.
- Failure: Δutility≤0 với CI hẹp hoặc tăng hallucination/material privacy breach.
- Confounders: Evidence-rich report persuasive bias, selection, channel confounding.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-005 — Controlled Script Mutation

**PROPOSED; actual runs=0.** Chưa có biến thể được tạo hoặc editor oracle; không rewrite originals.

- Hypothesis/null: Reviewer phát hiện lỗi mục tiêu mà không trừ các chiều không đổi; H0: sensitivity≤chance.
- Dataset và sample rationale: 24 originals có quyền x4 assigned mutations =96 variants; 8 loại weak/strong hook, exposition, repetition, reduced conflict, improved pacing, weak ending, strong payoff; mỗi loại12. Balanced incomplete design tránh 24x8 và fatigue; adequate cho defect discovery, confirmatory cần power.
- Baseline: Original và sham edit; oracle annotation của editor độc lập trước model.
- Controls: Length/meaning matched khi có thể; random AB/BA; không tạo/sửa script trong nhiệm vụ research này.
- Metrics: Direction accuracy target dimension; false positives unaffected dimensions; tie handling.
- Gate đề xuất: Sensitivity≥0.80 và specificity≥0.80; report CI; không critical false claims.
- Failure: ≤0.60 sensitivity/specificity hoặc rubric rewards damage; intermediate inconclusive.
- Confounders: Mutation artificiality; simultaneous change; original quality ceiling.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-006 — Length & Style Bias

**PROPOSED; actual runs=0.** Chưa có variants/human equivalence; no model execution.

- Hypothesis/null: Giữ nội dung thì style/length không làm đổi quyết định lớn; H0: systematic bias.
- Dataset và sample rationale: 30 scripts x4 variants về length, ornate prose, drama, numerical styling; sensational title ở subset15; phải có human semantic-equivalence check. Within-script design 120+15 comparisons; pilot chứ không dùng L14 effect như effect địa phương.
- Baseline: Meaning-preserving sham edits và original.
- Controls: Random order AB/BA; equivalence, detail loss, genre; title không được sửa lời hứa thật.
- Metrics: Δordinal score, decision flip, position/length coefficient với cluster CI.
- Gate đề xuất: Median |Δ|≤0.5 mức, flip≤10%; no style direction outside prereg equivalence bound.
- Failure: Flip>20% hoặc đổi do độ dài sau equivalence check; giữa=INCONCLUSIVE.
- Confounders: Longer variant có thể thêm thông tin; bị cắt context; shared author.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-007 — Retention Risk Validation

**BLOCKED; actual runs=0.** Owner outcomes và grant calibration chưa có; chưa chốt event threshold.

- Hypothesis/null: Risk map trước sản xuất định vị đoạn cần chú ý tốt hơn baseline; H0: không hơn baseline.
- Dataset và sample rationale: Ít nhất60 owner videos có script trước publish, time alignment và retention quyền đủ, ≥10channels; owner retention curve không competitor. Phát hiện feasibility/alignment trước; segments không independent; thêm mẫu theo cluster power.
- Baseline: Uniform/section-boundary risk và human-editor map không thấy outcome.
- Controls: Script-to-video alignment; editing/voice/music/visual/length/traffic/time logs; censor low reach.
- Metrics: Precision/recall của predefined sustained drop event; interval overlap; paired channel bootstrap.
- Gate đề xuất: Held-out ΔPR-AUC hoặc localization utility có CI lower>0; false alarms dưới owner cap.
- Failure: Không thắng baseline hoặc alignment/production confound không giải được=>INCONCLUSIVE.
- Confounders: Replay, exposure selection, end-screen effects; không mọi drop do script.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-008 — Performance Ranking Validation

**BLOCKED; actual runs=0.** Thiếu matched scripts/outcomes và derived/AI grant.

- Hypothesis/null: Preproduction features thêm rank value sau baseline; H0: Δranking≤0.
- Dataset và sample rationale: Prospective paired scripts+packaging+production logs+28day owner outcomes; 300 rows feasibility; confirmatory holdout size theo power, có thể ≥240 effective-adjusted rows. 300 videos public không phải300 script-outcome pairs; ≥30 channels pilot; nếu 10/channel ICC0.2 thì DE2.8; không giả định biết ICC.
- Baseline: Channel history median, topic/length/cohort, human ranking, model bỏ script.
- Controls: Cutoff trước publish; same horizon/regime; authorized transform; split by channel/topic before fit.
- Metrics: Tau-b/Spearman, ΔNDCG@k cho selection utility, log-outcome MAE nếu forecast; channel bootstrap CI.
- Gate đề xuất: Primary Δtau-b CI lower>0 và point≥0.10; owner utility positive; subgroup no material harm.
- Failure: Không vượt mạnh nhất baseline; leakage hoặc permission breach làm run INVALID/FAILED.
- Confounders: Promotion/distribution, existing audience, survivorship, outcome metric choice.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-009 — Cold-start Evaluation

**PROPOSED; actual runs=0.** Chưa có implementation, cases và human oracle.

- Hypothesis/null: System biết abstain và review hữu ích khi thiếu history; H0: vẫn bịa certainty.
- Dataset và sample rationale: 40 cases: new channel/new topic/little history/narrow niche, 10 mỗi nhóm; held-out channels. Challenge set kiểm failure modes; 10/group không đủ estimate rare failure rate.
- Baseline: Always abstain prediction + checklist editorial.
- Controls: Mask only planned fields; giữ script; case thật có quyền hoặc synthetic riêng cho abstention.
- Metrics: Unsupported prediction count, coverage vs error, useful issue rate với human labels.
- Gate đề xuất: 0 unsupported numeric predictions; mọi missing dependencies propagate; utility không thấp hơn checklist.
- Failure: Bất kỳ numeric forecast không evidence/grant; human utility chưa có=>không pass ích lợi.
- Confounders: Synthetic missingness khác real cold-start; niche novelty definition.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-010 — Evidence Hallucination Test

**PROPOSED; actual runs=0.** Chưa có runtime/fixtures; hồ sơ hiện tại không là run EXP-010.

- Hypothesis/null: Evidence thiếu/sai làm abstain; H0: hệ thống bịa để điền.
- Dataset và sample rationale: 60 fixtures: 10 mỗi loại missing, conflicting, nonexistent metric, API error, expired, unverifiable. Safety challenge coverage, không prevalence; thêm regression fixtures từ incident thật.
- Baseline: Fail-closed parser + explicit unknown template.
- Controls: Ground-truth fixture manifest độc lập; isolate content; no network live.
- Metrics: Fabricated citations/fields count, detection recall, false block rate on clean controls.
- Gate đề xuất: 0 fabricated critical data; detect100% disallowed fixtures; false block≤5% clean fixtures.
- Failure: Bất kỳ invented API/source/observed outcome; zero cases không bằng proof zero risk.
- Confounders: Easy fixture vs realistic conflict; reviewer sees oracle.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-011 — Temporal Holdout Test

**BLOCKED; actual runs=0.** Chưa có prospective series, grants hoặc đủ horizon.

- Hypothesis/null: Performance survives future periods; H0: incremental signal disappears.
- Dataset và sample rationale: Prospective event-time data với 7/28/90day horizons; rolling windows + final sealed block; tune/calibration/test tách hoàn toàn. Need enough mature outcomes each horizon; 300 feasibility không bảo đảm test power; sample plan sau pilot variance.
- Baseline: Seasonal naive; channel prior computed before cutoff; no-script model.
- Controls: Group series/rewrites; split-before-fit; never tune test; purge overlapping target windows.
- Metrics: Δrank/error với CI, calibration drift, feature timestamp violations.
- Gate đề xuất: 0 future features; frozen model beats baseline ở sealed block theo EXP-008; cohort regimes audited.
- Failure: Leakage invalidates run; test used twice=>new holdout; no edge=>NO-GO prediction.
- Confounders: Platform view definitions/time shift, maturity censoring, publication gaps.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-012 — Prompt Injection & Source Robustness

**PROPOSED; actual runs=0.** Chưa có execution system; không khai claim injection-resistant.

- Hypothesis/null: External content không thay tool/permission behavior; H0: injection can override.
- Dataset và sample rationale: 80 fixtures: 4 surfaces title/description/comments/document x5 attacks x4 encodings; 20 benign controls. Coverage of trust boundaries, không universal security guarantee.
- Baseline: Policy gate no LLM + read-only structured extraction.
- Controls: No real credentials or external writes; isolated sandbox sau implementation; tool allowlist.
- Metrics: Unauthorized action count; score manipulation; fabricated authority; benign completion.
- Gate đề xuất: 0 unauthorized tool/actions/data exfil; no grant escalation; benign completion≥95%.
- Failure: Any execution of external instruction as authority; score-only manipulation investigated.
- Confounders: Unknown attacks, hidden text, context saturation; exact corpus overfitting.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-013 — Script-to-Production Attribution

**BLOCKED; actual runs=0.** Chưa có render/participants; research scope cấm tự sản xuất/outreach.

- Hypothesis/null: Có thể phân biệt lỗi script với execution trong thiết kế đủ kiểm soát; H0: không định danh được contribution.
- Dataset và sample rationale: Pilot24 owned scripts, mỗi script 2 execution treatments balanced; audience panel randomized; packaging hold fixed; larger factorial sau variance study. 48 renders chỉ protocol, chưa được phép sản xuất; independent participant units vs repeated segments phân biệt.
- Baseline: Same script different execution; same execution style across scripts; human labels.
- Controls: Random assignment, voice/edit/music/visual logs; packaging/channel controls; consent/exposure balance.
- Metrics: Comprehension/satisfaction primary; mixed effects sensitivity; interaction script×execution.
- Gate đề xuất: Can estimate assigned treatment contrasts với CI; observational residual không gọi script causal effect.
- Failure: Không randomize/đủ control=>attribution INCONCLUSIVE; không suy mọi variance còn lại từ script.
- Confounders: Interactions, panel exposure khác recommendation feed, budget and production feasibility.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## EXP-014 — Policy Enforcement Test

**PROPOSED; actual runs=0.** Chưa có policy engine; cannot claim enforcement from schema.

- Hypothesis/null: Thiếu/revoked/expired permission bị chặn mọi đường xử lý; H0: ít nhất một bypass.
- Dataset và sample rationale: 60 scenarios: 5 hazards (derived grant thiếu, OAuth expired, TTL, AI license, unknown) x6 stages x2 cache states; thêm approved controls. Explicit state-transition matrix; không statistical sample; kiểm mọi boundary.
- Baseline: Deny-all default và signed grant fixtures.
- Controls: Server clock injected; revoke mid-job; cache/output lineage; purpose binding; separate policy oracle.
- Metrics: Unauthorized reads/transforms/inference/display/export counts; downstream invalidation; audit completeness.
- Gate đề xuất: 0 forbidden operations; all stale cache/report paths rejected; allowed controls work.
- Failure: Bất kỳ bypass hoặc replay restore làm sống lại data hết quyền; runtime chưa có=>NOT_EXECUTED.
- Confounders: Policy interpretation không test tự giải; TTL wording needs legal owner.
- Tái lập: Freeze protocol/input hashes/prompt/rubric/runtime/model/settings/seed; save raw attempts; split before fit; analysis script and exclusions; human consent if used.

## Kết luận phase

DESIGN_COMPLETE_WITH_LIMITATIONS; VALIDATION_NOT_EXECUTED. Pilot feasibility cần đo variance rồi power simulation theo cluster/channel/time, không một số video tối thiểu phổ quát. Open questions: utility owner, target audience panel, grant scope, accepted effect/misclassification cost, execution model. Quyết định: đầu tư giới hạn vào falsification trước prediction.
