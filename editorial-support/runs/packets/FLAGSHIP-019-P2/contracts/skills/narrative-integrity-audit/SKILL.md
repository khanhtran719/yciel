---
name: narrative-integrity-audit
description: Audit material narrative claims, chronology and financial mechanisms against scoped sources and simulation ledgers, returning evidence-bound PASS, FAIL, HOLD or NOT RUN. Use for factual/financial integrity, not prose preference or investment/legal advice.
---

# S4 — Narrative integrity (experimental, repo-local)

Use [N5](../../standards/narrative-writing-standard-v1.0.md#n5--tiền-sự-phục-hồi-và-khả-năng-sống-tiếp), [R3–R4](../../standards/research-standard-v1.0.md) and [EDR3–4](../../standards/editorial-standard-v1.0.md). Independent auditor is optional unless the task/gate demands it; always declare actual actor and whether self-review. Do not grant literary/human approval from arithmetic.

## Scope and evidence

Require actual claim passages with artifact/version/hash, material decisions they affect, source content + provenance/locators, time/place/model, units/periods/assumptions and financial schedule when relevant. Scope can be a passage rather than full script; name uninspected parts. Evidence labels SOURCE, INTERPRETATION, HYPOTHESIS, VERIFIED-with-oracle and SIMULATION are distinct. A source saying X is not independent proof of X; an assumption cannot verify itself.

For every material claim: quote minimally with locator, identify oracle and applicability, compare, return PASS-in-scope/FAIL/HOLD/NOT RUN with reasoning, affected dependencies and required correction/recheck. Missing source, truncated content, abstract-only evidence or unknown effective period => HOLD if material. NOT RUN is an explicit unperformed check, never passing by omission. Conflicting sources need scope/date/definition reconciliation; do not choose the convenient one.

Legal claims require official text, amendments/effective dates/transitions, jurisdiction, subject and conditions for the story time. Current law is not automatically historical law. Do not infer full compliance from one document. With synthetic rule fixtures, evaluate only consistency with supplied fictional rule; no real-world legal claim. For actual law/source retrieval use available research tools and verify content; do not guess rates/procedures. Narrow/remove claim and recheck if scope cannot be established; a disclaimer alone does not clear HOLD.

## Financial and causal checks

Separate owner capital, earned revenue, cash receipts, incurred costs, payments, customer advances and undelivered obligations, receivables/payables, debt, assets, withdrawals and owner labor. Compute only quantities supported by supplied records. A month-end surplus does not establish ability to pay on a prior day. Same totals with different timing may yield different liquidity. Owner draws are neither expense nor proven capital recovery. Unknown owner labor => economic profit unknown; assets book values are not sale values.

Optional standard-library helper: `python3 studio/integrity.py ledger.json`. Read [ledger contract](../../studio/integrity-contract.md) before mapping data. It checks only declared simulated event arithmetic/time order; does not parse a narrative, fetch sources, validate tax/accounting law, infer missing transactions, or grant G4. Never invent a loan or move payment dates to avoid negative cash. Increase time resolution only where a passage needs it.

For recovery, compare script with ledger: who buys, why, delivery capacity, acceptance/payment timing, retained costs. Correct totals cannot justify an unsupported causal bridge. Knowledge chronology checks what the character could know at the time, not merely when the researcher found a source.

## Output and recheck

Return claim-by-claim status, locator, oracle/evidence snapshots, observed calculation or contradiction, materiality, limits, and canonical findings where needed. Finding shape follows [foundation contract](../../studio/contracts.md) and EDR3; missing evidence is not a confirmed error. A completed audit may contain FAIL/HOLD/NOT RUN. Overall PASS must be explicitly scoped and must not hide a material unperformed check.

Coordinator preserves report/execution and imports G4 assessment only for actual current scope, with rechecks/claims/limits. Confirmed Critical/material HOLD requires canonical disposition; resolved requires changed_or_removed_claim, exact evidence snapshots and current rechecked affected artifacts. G4 cannot pass because a limitation was merely disclosed. Report after a changed final/ledger/source binds new versions; do not overwrite old receipts. G5 stays PENDING until actual designated-human acceptance on current final.
