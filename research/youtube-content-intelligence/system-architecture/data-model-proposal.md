# Data model và lifecycle

| Entity | Khóa và fields chính | Invariant |
|---|---|---|
| Artifact | artifact_id, revision, sha256, path, genre, owner, created_at | Review bind exact bytes; no overwrite history |
| EvaluationRequest | request_id, mode, cutoff, artifact refs, rubric_version, purpose | Required inputs explicit, no invented defaults |
| Source/Evidence | evidence_id, URL/path, locator, retrieved_at, status, content_hash, claim_type, grant_id | Source nói ≠ sự thật được xác minh; content scope documented |
| PermissionGrant | grant_id, issuer, scope/source/operations, purpose, ai_usage, expiry, policy_version, evidence | UNKNOWN/PENDING cannot authorize |
| MetricDefinition | metric_id, API field, units, denominator, format, regime_start/end | View definitions not mixed across regimes |
| Snapshot | source_id, observed_at, event_time, raw allowed fields, expires_at | Legal storage class, refresh before reuse |
| Assessment | evaluation_id, dimension_id, score/null, scale, confidence, reasons, evidence refs | Missing not zero; independent dimensions |
| Issue | id, severity, confirmed, material_hold, affected artifact/locator, recommendation, criterion | Hypothesis distinct from confirmed error |
| Decision | recommendation enum, blocker IDs, human_status, rationale | No automatic production approval |
| ValidationRun | protocol/version, raw runs, split ids, baseline, metric+CI, status | EXECUTED needs actual receipts |
| Outcome | publication_id, cutoff/horizon, owner data refs, production logs, censoring | Never input future feature to pre-release model |
| LineageEdge | parent, child, operation, grant/purpose version | Expiry/revocation propagates to derived outputs |

Event time, publication time, feature cutoff and retrieval time are distinct. Display local dates Asia/Ho_Chi_Minh; canonical timestamps UTC with timezone. Money stores decimal/integer minor units and currency; duration canonical seconds with parser by endpoint; missing inaccessible IDs remain missing. Native strings of large counters not silently rounded in JS.

Retention is per source and data class: [governance](../compliance/data-governance-policy.md), not universal30 days. Approved statistical aggregates may have up to36 calendar months under exact amendment/accepted use case; source textual data remains separately restricted. Owner authorization has distinct exceptions and rechecks. Titles/comments/raw excerpts never inherit aggregate TTL automatically. No vector/embedding storage unless same grant covers it.

Deletion procedure proposed: stop jobs → traverse lineage → purge/redact/cache invalidate → record minimal permitted tombstone → verify outputs/exports accessible within managed scope → backup restore reapplies tombstones. Legal requirement may outweigh reproducibility; report hash cannot be used to justify retaining prohibited content. Third-party downstream copies outside control are a design risk and export must be gated.
