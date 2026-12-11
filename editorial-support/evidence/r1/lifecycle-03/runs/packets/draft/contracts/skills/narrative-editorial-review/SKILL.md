---
name: narrative-editorial-review
description: Critique a complete Narrative Lab script against its own brief, preserve useful passages, and hand off actionable version-bound findings to the writer. Use for independent draft/final editorial review, not writing or source-only fact checking.
---

# S3 — Independent script critique (experimental, repo-local)

Use [Editorial Standard EDR1–4](../../standards/editorial-standard-v1.0.md) and the selected brief. Load relevant [writing sections](../../standards/narrative-writing-standard-v1.0.md) only when a finding needs them. This packages an existing review procedure; it is not a validated narrative technique or publication approval. No global install or autonomous model dispatch.

## Entry and reading

Require whole actual script, stable artifact ID/version/hash, own brief/perspective/duration, author identity and review execution identity. A fresh actor is required for independent review; author self-review remains useful but cannot grant G3. If text is missing, truncated or only summary, return BLOCKED/PARTIAL and exact missing scope. Do not infer full read from a file hash, tool exit, or summary. Read in bounded chunks until every passage is present, or consume a complete supplied packet; retain read ranges and exact bytes hash. This step applies even when previous scores/reports exist.

First read the script and brief without desired verdict, development log, scores or seed oracle. Source/ledger context may then be opened for specific factual uncertainty. If caller supplies old opinions, disclose contamination; do not pretend blindness. Do not load the historical corpus by default.

When comparative scope is explicitly assigned, first complete the own-brief reading, then use the supplied index and selected actual passages of a relevant prior work. Keep own-brief judgment separate from portfolio concerns. Identify useful similarity, possible loss of individuality and counterevidence where supported; no finding quota. Repeated motifs, decent protagonists, chronology and quiet endings may remain appropriate. Do not force vice, tragedy, non-linearity or a winner for novelty. State which historical excerpts were read; a partial comparison is not a full-corpus review, and similarity is not measured audience boredom.

## Judgment and handoff

Answer whether the actual choices, knowledge, constraints and ending deliver the brief. A workplace drama need not teach business economics; a quiet passage may establish a person, time, contrast or payoff. Protect concrete strengths and counterevidence. Missing optional structures or a guideline SHOULD alone is not a finding. No quota of findings, no forced winner, no total score, no claimed audience response.

Prioritize actionable findings. Each includes stable ID, severity Critical/Major/Minor, confirmed boolean, material_hold boolean, affected artifact IDs, locator tied to version and short supporting text, summary/problem, impact, proposed change, verification criterion and limitation/counterevidence. Use Critical only for a supported material integrity error; a material uncertainty is HOLD, not confirmed falsehood. Merge repeated instances of one mechanism when useful. Keep suggestions distinct from blockers; do not manufacture legal/practitioner expertise.

Output a review with input snapshots, read scope, reviewer/execution identity, strengths to preserve, findings, disposition for revision, and limits. COMPLETE means completed review, **not** all findings resolved. No canon rewriting or own approval. Return bounded PARTIAL if deadline prevents full review; keep completed findings.

## Foundation integration

Coordinator uses [schema 2 contract](../../studio/contracts.md): register raw/normalized report and actual execution receipt as separate permitted evidence, bind exact snapshots, create G3 assessment with full_read, strengths, structured findings, disposition and execution_receipt. In live projects use independent_review, never fixture. Transfer confirmed Critical/material HOLD into canonical findings with origins `{report_id: snapshot}`, disposition and affected scope before G3 can pass into revision. S3 does not claim that this manual import authenticates the actor or verifies findings.

Writer owns one targeted revision, preserves raw review/draft and gives reasons for accept/reject/defer. G4 remains blocked by unresolved material findings; after changed final, old review is historical and recheck scope must be explicit. If independent reviewer unavailable, retain PENDING; do not change author identity to simulate independence. Runtime budgets/retry and write permissions remain foundation/coordinator responsibilities.
