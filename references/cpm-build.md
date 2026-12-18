# Building a CPM programme

1. **Scope and WBS**: by area/zone, then trade or system; align with the BOQ and the payment
   structure so progress and cost can be linked.
2. **Activities**: verb + object + location ("Pour slab L3 Zone A"). Duration ideally ≤ one update
   period (e.g. 20 working days) for site activities; longer only for procurement or design.
3. **Logic**: every activity has a predecessor and a successor (except start/finish milestones).
   Prefer finish-to-start; use start-to-start with lag sparingly; avoid leads (negative lags).
4. **Durations**: quantity ÷ (crew productivity × crews) — record the basis.
5. **Calendars**: working days, holidays, Ramadan hours, summer midday break for outdoor work,
   night-work permits.
6. **Procurement and approvals**: submittals, review periods (from the contract), fabrication,
   delivery — often the real critical path.
7. **Constraints**: only contractual dates (access dates, milestones). Never use constraints to
   force dates that logic should drive.
8. **Resources**: load key crews and plant; check histograms for unrealistic peaks.
9. **Calculate**: forward pass (ES, EF), backward pass (LS, LF); total float TF = LS − ES;
   free float = earliest ES of successors − EF.
10. **Review** with the site team and subcontractors; then quality-check and submit.

Software notes: in Primavera P6 use retained logic (or progress override only with a documented
reason) and keep the data date consistent; in MS Project avoid manually scheduled tasks for the
contract programme.
