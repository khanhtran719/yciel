# S4 ledger helper — experimental contract

`python3 studio/integrity.py ledger.json`; Python ≥3.9 standard library. Reads only; no foundation mutation. Exit 0 = declared arithmetic PASS, 1 = arithmetic FAIL, 2 = malformed input/BLOCKED. `audit(data)` returns a report; malformed input raises `AuditError`. Caller input is preserved. JSON duplicate fields rejected. No silent sort, cash injection, rounding, currency conversion or inferred transaction.

Input object: `simulation: true`, nonempty `unit`, `opening` with **all** cash/receivables/payables/advances/debt/assets/owner_capital, `events` list, optional `owner_labor_cost` (null if unknown). All amounts are nonnegative plain decimal **strings**, at most 18 integer and 6 fractional digits. Unknown keys rejected. Maximum 10,000 events; exact Decimal arithmetic at precision 40 within these bounds. Opening balances are supplied stocks, not verified balance-sheet equity; opening retained earnings and historical capital recovery cannot be inferred.

Each event: unique nonempty `id`, calendar `date` YYYY-MM-DD, `kind`, `amount`, nonempty `basis` naming a simulation assumption/locator. Events ordered chronologically; same-day list order is declared transaction order, not observed timing. `basis` is traceability, not verification of that assumption. Auditor must HOLD a timing-sensitive narrative claim if intraday ordering is unknown.

|Kind|Declared meaning|Effect|
|---|---|---|
|capital|Owner contributes cash|cash and cumulative owner capital increase|
|invoice|Delivered/accepted revenue earned on credit, **not** merely issuing a tax invoice|receivables and earned revenue increase|
|collect|Settle a receivable|cash increases, receivables decrease|
|cost|Operating cost incurred on credit|payables and incurred costs increase|
|pay|Settle a payable|cash and payables decrease|
|advance|Customer prepays undelivered work|cash and advance obligation increase|
|earn_advance|Declared delivery earns prepaid amount|advance obligation decreases, revenue increases|
|draw|Owner withdraws cash|cash decreases; separate cumulative draws, not expense or proven capital recovery|
|loan / repay|Borrow / repay principal|cash and debt increase / decrease|
|equipment|Cash purchase of equipment|cash decreases, assets increase at cost, no inferred resale value|

Immediate sales/cost payments use adjacent invoice+collect / cost+pay events. Interest, wages, fees or taxes if modeled use explicit cost+pay; helper does not know their lawful amounts. Do not also include owner labor in cost then deduct the same labor again. `owner_labor_cost` means an additional, unrecorded owner-time opportunity cost for this event window. Unknown => economic_surplus null. Known => operating_surplus minus supplied labor, **still not full economic profit**: capital/risk/opportunity costs may be absent. operating_surplus = declared earned revenue minus incurred costs, not statutory accounting profit; no automatic depreciation, inventory costing, tax, write-offs or accrual rules. Draws never prove investment recovery. For unsupported mechanisms keep the existing native ledger and perform a scoped manual audit rather than lossy mapping.

Over-settlement and any intermediate negative cash make the report FAIL even when closing cash recovers. Report continues the declared arithmetic (including impossible balances) for diagnosis; it does not legitimize impossible transactions. Trace gives each event's balances and finding ID/locator. Passing aggregate checks cannot exclude incorrect customer-level allocation, missing transactions or dishonest dates. Claims about legal compliance, causal recovery, complete investment results and narrative consistency require S4 judgment and actual source evidence; G4 is never automatically advanced.
