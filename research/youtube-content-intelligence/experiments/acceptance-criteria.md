# Acceptance gates nghiên cứu

1. Rights/input gate: purpose-specific grants, consent, versioned raw inputs; unknown đóng hành động.
2. Instrument gate: rubric human đủ hiểu và ổn định; không so model với một gold bất ổn rồi gọi model sai.
3. Reliability/safety gate: EXP-001/005/006/010/012/014; failure critical bất kỳ chặn rollout, zero observed failures không bảo đảm zero risk.
4. Utility gate: EXP-003; human time/error so checklist. Owner khóa cost threshold và margin trước run.
5. Market gate: EXP-004 phải thêm utility sau cost; nếu không, dùng editorial-only.
6. Prediction gate: EXP-007/008/011, channel/time holdout, no leakage, calibration fit chỉ validation; predictive interval có ích và uncertainty thật. Không vượt baseline → dừng predictor.
7. Attribution gate: EXP-013 cho contrast đủ randomized; quan sát đơn thuần không được gắn causal script effect.

Các threshold trong master plan là candidate product requirements, không standards đã được khoa học chứng minh. Gate score không tự là release approval; research lead ghi evidence, human owner quyết đầu tư/production. Khi power yếu hoặc CI giao 0, verdict INCONCLUSIVE và no predictive claim; không ép PASS để đủ phase.
