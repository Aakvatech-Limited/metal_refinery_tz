# Metal Refinery TZ — Product backlog

Single source of truth for generic precious-metal refinery development, ERPNext integration and implementation readiness. Target: Frappe/ERPNext v16. No tenant-specific defaults or commercial commitments.

## Tracking rules

Stable MR IDs; statuses: Pending assessment, Pending, In progress, Partial, Reported implemented (unverified), Verified, Blocked, Deferred. Existing roadmap checkmarks are historical claims, not verified completion. Additional items may overlap existing capabilities: inspect and reuse before coding; cross-link duplicates instead of implementing twice. For each item maintain priority (initially unassigned), owner, dependencies, PR/commit, test evidence, limitations and acceptance outcome in the item or linked tracking record. No item is Verified without evidence. Configurable policies must be approved before financial posting. Separate reusable app features from site configuration and optional integrations.

## Existing delivery commitments (migrated)

## Phase 1 — Foundation
- **MR-001** — Reported implemented; verification pending — Frappe v16 app metadata, modules, package, CI. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-002** — Reported implemented; verification pending — `version-16` and `version-16-hotfix` branches. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-003** — Pending — Install/migrate on a live Frappe/ERPNext v16 test site. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.

## Phase 2 — Intake, assay and settlement
- **MR-004** — Reported implemented; verification pending — Metal Intake/Measurements/Samples and Metal Lot. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-005** — Reported implemented; verification pending — Metal Assay/Results, Price Fixing and Purchase Settlement. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-006** — Reported implemented; verification pending — Opt-in *draft* Purchase Receipt / Purchase Invoice / toll Sales Invoice generation bridge. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-007** — Pending — Automatic submission and finalized stock/GL posting, with approved valuation and tax rules. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.

## Phase 3 — Refining
- **MR-008** — Reported implemented; verification pending — Refining Batch, Inputs/Outputs, Refining Operation and Reconciliation. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-009** — Reported implemented; verification pending — Mass balance and Metal Exception checks. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-010** — Pending — Multi-metal recovery, partial lot allocations, full ERPNext production integration. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.

## Phase 4 — Vault, custody, tolling and export
- **MR-011** — Reported implemented; verification pending — Whole-lot Metal Custody Transfer and physical Metal Custody Count. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-012** — Reported implemented; verification pending — Metal Bar Register checked against produced fine-metal output. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-013** — Reported implemented; verification pending — Toll Refining Agreement, Rate and Toll Refining Job. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-014** — Reported implemented; verification pending — Metal Release Authorization and customer-owned export shipment documentation. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-015** — Reported implemented; verification pending — Sidebar/Workspace, Dashboard Chart, Number Cards and Dashboard updated. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-016** — Pending — Real Frappe v16 deployment, workflow and user-role verification. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-017** — Pending — Partial lot/metal allocation engine and customer-owned metal custody ledger. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-018** — Pending — Automatic ERPNext invoicing/stock accounting and export integrations. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.

## Phase 5 — Reporting and readiness
- **MR-019** — Reported implemented; verification pending — Initial operational count cards and grouped charts. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-020** — Reported implemented; verification pending — Intake traceability, batch yield/variance, and custody/bar operational reports. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-021** — Pending — Financial valuation and GL reconciliation reports (await ownership and posting specification). Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-022** — Reported implemented; verification pending — Per-metal ERPNext Item mappings, operation-cost allocation tags and draft WIP transfers. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-023** — Pending — Finished bullion manufacture/repack stock entries and capitalized operating costs. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-024** — Pending — Workflow/permission review for custody and release, two-party authenticated handover. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.
- **MR-025** — Pending — Site UAT, multi-user concurrency, cancellation and regression tests. Acceptance: demonstrate the stated capability with positive, negative and permission tests as applicable; attach exact commit and test evidence.


## Additional requirements

### Foundation and configuration

- **MR-026** — Pending assessment — **Legal entities and locations.** Acceptance: Configure multiple companies, branches and refinery locations without fixed counts; demonstrate isolation and consolidated visibility.
- **MR-027** — Pending assessment — **Warehouse hierarchy.** Acceptance: Configure raw metal, transit, lab samples, WIP, recoverables and finished goods warehouses; verify stock movements.
- **MR-028** — Pending assessment — **Accounting dimensions.** Acceptance: Map cost centers, branches and stock valuation by company; reconcile sample ledger postings.
- **MR-029** — Pending assessment — **Users and roles.** Acceptance: Configure branch buyer, manager, receiver, lab, production, quality, sales/export, finance and management access; test cross-branch restrictions.
- **MR-030** — Pending assessment — **Onboarding.** Acceptance: Document supported install order, setup, mappings, first intake and safe retry; verify clean-site first use.
- **MR-031** — Pending assessment — **Settings.** Acceptance: Company-specific valuation, units, precision, tolerances, price/deduction policies and approval thresholds; no hardcoded customer values.

### Buying, settlement and stock

- **MR-032** — Pending assessment — **Seller registration.** Acceptance: Link individual and corporate sellers to ERPNext Supplier; maintain history and source references.
- **MR-033** — Pending assessment — **Branch purchase capture.** Acceptance: Record gross weight, declared purity, price, deductions, value, branch, operator and evidence; calculate approved settlement consistently.
- **MR-034** — Pending assessment — **Initial assay and pricing.** Acceptance: Record estimated purity and version price fixing; support approved subsequent adjustments without overwriting history.
- **MR-035** — Pending assessment — **Settlement and payment.** Acceptance: Apply confirmed seller valuation and payment policy, generate linked ERPNext documents and reconcile settlement.
- **MR-036** — Pending assessment — **Purchase register.** Acceptance: Reconcile branch buying against stock receipts, payments and accounting; drill down to source.
- **MR-037** — Pending assessment — **Lot inventory.** Acceptance: Track gross and fine-metal mass separately by metal, lot, ownership, location and purity; prevent double counting.
- **MR-038** — Pending assessment — **Dispatch and receipt.** Acceptance: Track branch dispatch, in-transit inventory, partial receipt, shortage/excess and quantity/purity differences; block further processing until authorized verification.
- **MR-039** — Pending assessment — **Lot genealogy.** Acceptance: Preserve source lot lineage through splits, merges, transfer, assay and processing; reconcile allocated balances.
- **MR-040** — Pending assessment — **Recoverable transfers.** Acceptance: Control movement of unreacted material and recoverables by ownership and available quantity.

### Laboratory and assay

- **MR-041** — Pending assessment — **Sample hierarchy.** Acceptance: Register several samples with differing purity under one lot; link source quantity and identifiers.
- **MR-042** — Pending assessment — **Assay methods.** Acceptance: Record XRF, fire assay, melting assay and configurable methods; retain instrument and operator metadata.
- **MR-043** — Pending assessment — **Instrument import.** Acceptance: Support validated manual entry and file import for Fisher and Niton or equivalent devices; reject malformed or duplicate imports.
- **MR-044** — Pending assessment — **Direct instrument interfaces.** Acceptance: Conditional: validate vendor specifications, access and supported protocol before implementing direct integration.
- **MR-045** — Pending assessment — **Repeated assays.** Acceptance: Retain successive results, selected authoritative result, reasons and approval history; no silent replacement.
- **MR-046** — Pending assessment — **Sample combination.** Acceptance: Apply configurable small-sample eligibility thresholds; process larger samples separately; preserve contribution weights and lineage.
- **MR-047** — Pending assessment — **Variance approval.** Acceptance: Compare declared, initial, verified and final results; route exceptions by configurable tolerance.
- **MR-048** — Pending assessment — **Certificates.** Acceptance: Generate approved printable assay register and certificate templates with lot/bar identity, results and authorized sign-off.
- **MR-049** — Pending assessment — **Final bar assay.** Acceptance: Restrict final post-refining assay to approved bar process; link verified result to release.

### Refining, recovery and bars

- **MR-050** — Pending assessment — **Batch eligibility.** Acceptance: Select only verified available lots or approved recoverables; record source ownership and reservations.
- **MR-051** — Pending assessment — **Inputs and issues.** Acceptance: Record input weight, purity and fine content by metal; issue raw materials and approved chemicals/consumables.
- **MR-052** — Pending assessment — **Operation recording.** Acceptance: Capture refining stages, operators, intermediate lots, residuals and output assays.
- **MR-053** — Pending assessment — **Batch cost allocation.** Acceptance: Allocate chemicals, consumables and approved processing overhead; reconcile to ERPNext valuation and GL.
- **MR-054** — Pending assessment — **Mass balance.** Acceptance: Reconcile physical and per-metal fine mass separately with explicit losses, recoverables and adjustments; prevent closure outside approved tolerance.
- **MR-055** — Pending assessment — **Multi-round recovery.** Acceptance: Reintroduce recovered material with lineage and available balance; prohibit duplicate consumption; support multiple recovered metals and ownership.
- **MR-056** — Pending assessment — **Loss and by-product accounting.** Acceptance: Apply approved recognition and valuation policies, with variance reasons and finance authorization.
- **MR-057** — Pending assessment — **Bar production.** Acceptance: Generate unique bar identity and link to batch, weight, final purity and fine content; create authorized finished stock movements.
- **MR-058** — Pending assessment — **Quality release.** Acceptance: Record accepted/rejected status; prevent unauthorized sale, dispatch or release; enforce server-side.
- **MR-059** — Pending assessment — **Bar reprocessing.** Acceptance: Conditional: approved regeneration/reprocessing with original identity history, reversal and new output linkage.
- **MR-060** — Pending assessment — **Yield and cost reconciliation.** Acceptance: Show batch inputs, outputs, recoverables, loss, yield, cost and variance; reconcile stock and GL.

### Sales, exports and fiscal

- **MR-061** — Pending assessment — **Buyer masters.** Acceptance: Configure domestic and international customers and relevant currencies.
- **MR-062** — Pending assessment — **Bar sales.** Acceptance: Select available approved bars; prevent duplicate allocation and retain lineage on order, invoice and delivery.
- **MR-063** — Pending assessment — **Pricing and deductions.** Acceptance: Configure purity-based valuation, royalty and refining deductions by entity, effective date and applicability; rates and legal basis require approval.
- **MR-064** — Pending assessment — **Domestic/export classification.** Acceptance: Separate domestic and export transactions; retain shipment references, certificates and supporting documentation.
- **MR-065** — Pending assessment — **Receivables and profitability.** Acceptance: Post authorized sales and receivables; show transaction profitability from verified costs.
- **MR-066** — Pending assessment — **Final buyer assay.** Acceptance: Link buyer-confirmed weight and purity to original sale/shipment, compare internal assay and calculate fine-metal and value variance.
- **MR-067** — Pending assessment — **Positive and negative adjustments.** Acceptance: Require reason, evidence and independent approval; generate authorized credit/debit or other approved documents; reconcile inventory/settlement/GL and prevent duplicate posting.
- **MR-068** — Pending assessment — **Fiscal provider configuration.** Acceptance: Confirm provider, API, entity, credentials and supported invoice/adjustment types; store secrets securely.
- **MR-069** — Pending assessment — **Fiscal submission.** Acceptance: Send eligible domestic/export invoices, capture receipt identifiers and responses; track pending/rejected/success states.
- **MR-070** — Pending assessment — **Fiscal retry and reconciliation.** Acceptance: Provide controlled idempotent retries, integration logs and invoice-to-receipt reconciliation.
- **MR-071** — Pending assessment — **Fiscal adjustments.** Acceptance: Conditional on provider capability and approved tax treatment; reconcile linked credit/debit documents.

### Finance and workforce implementation

- **MR-072** — Pending assessment — **Chart of accounts.** Acceptance: Configure buying, inventory, production, losses, recoverables, sales, AP/AR, cash and bank accounting.
- **MR-073** — Pending assessment — **Multi-currency.** Acceptance: Support USD/TZS and configured currencies; two same-day transactions may use different authorized rates.
- **MR-074** — Pending assessment — **FX and settlement.** Acceptance: Reconcile realized/unrealized exchange differences, customer and supplier settlements and manual rate exceptions.
- **MR-075** — Pending assessment — **Financial statements.** Acceptance: Use standard P&L, balance sheet, trial balance and GL; reconcile operational events to financial postings.
- **MR-076** — Pending assessment — **HRMS configuration.** Acceptance: Configure employees, organization, salary structures, components, leave and attendance using supported HRMS version.
- **MR-077** — Pending assessment — **Biometric attendance.** Acceptance: Conditional API/import integration with verified device mapping, missing/duplicate attendance handling and test cycle.
- **MR-078** — Pending assessment — **Payroll and cash disbursement.** Acceptance: Apply approved statutory components; record cash salary acknowledgements, approval and liability/payment GL reconciliation.
- **MR-079** — Pending assessment — **HR reporting.** Acceptance: Provide attendance, payroll register, payslips and cash disbursement reports.

### Approval, audit and analytics

- **MR-080** — Pending assessment — **Approval matrix.** Acceptance: Configure independent initiation/approval for purchases, receipt variance, assay, batch closure, loss, bar release, export adjustment, FX and cash payroll.
- **MR-081** — Pending assessment — **Audit trail.** Acceptance: Record user, timestamps, reasons, attachments and original references for material changes and status transitions; prevent unauthorized amendments.
- **MR-082** — Pending assessment — **Posting authorization.** Acceptance: Enforce company/branch/warehouse and role checks server-side for stock and financial postings; test bypass attempts.
- **MR-083** — Pending assessment — **Branch stock and purchase analytics.** Acceptance: Report stock and fine content by branch, purchasing history and dispatch-to-receipt reconciliation.
- **MR-084** — Pending assessment — **Lab analytics.** Acceptance: Report declared versus verified purity and all assay stages/history.
- **MR-085** — Pending assessment — **Refining analytics.** Acceptance: Report batch yield, recoverables, losses, chemicals and processing costs.
- **MR-086** — Pending assessment — **Bar inventory analytics.** Acceptance: Report available, reserved, approved, rejected and dispatched bars with purity and genealogy.
- **MR-087** — Pending assessment — **Export and fiscal analytics.** Acceptance: Report buyer assay adjustments, deductions, invoice/fiscal status and reconciliation.
- **MR-088** — Pending assessment — **FX and workforce analytics.** Acceptance: Report transaction exchange rates/differences, attendance and payroll cash disbursements.
- **MR-089** — Pending assessment — **Management dashboard.** Acceptance: Consolidate permission-safe branch, refinery and financial KPIs; validate definitions, drilldowns, Dock, Sidebar, Workspace, Number Cards, Charts and Dashboard.

### Deployment, migration and acceptance

- **MR-090** — Pending assessment — **Discovery baseline.** Acceptance: Approve functional requirements, valuation rules, workflows, accounting design and acceptance owners before development.
- **MR-091** — Pending assessment — **Hosting readiness.** Acceptance: Confirm capacity, connectivity, security, backup retention, storage, concurrency and recovery; do not assume offline capability.
- **MR-092** — Pending assessment — **Opening migration.** Acceptance: Load agreed company/branch, warehouse, supplier/customer, employee, accounts, balances, opening lots and bars, outstanding AP/AR and approved open transactions.
- **MR-093** — Pending assessment — **Migration validation.** Acceptance: Provide templates, trial import, exception report and signed stock/financial reconciliation; historical transactions excluded unless agreed.
- **MR-094** — Pending assessment — **Training and UAT.** Acceptance: Train role-based users; record attendance, positive/negative/exception test results and sign-off.
- **MR-095** — Pending assessment — **Production cutover.** Acceptance: Require accepted deliverables, reconciled opening data, deployment and rollback plan, operational handover and stabilization.
- **MR-096** — Pending assessment — **Change control.** Acceptance: Track approved scope, change requests, effort/cost/schedule impact and explicit acceptance of residual issues.
- **MR-097** — Pending assessment — **Maintenance boundaries.** Acceptance: Document support for accepted features and existing integrations; separately approve major enhancements, new integrations, hardware and large data corrections.

## Open policy and integration decisions

1. Legal entities, operational locations and ownership model.
2. User counts, categories and roles.
3. Seller payment and valuation basis.
4. Assay methods, tolerances and variance policies.
5. Sample combination thresholds.
6. Loss, recoverable and by-product accounting.
7. Deduction bases, rates and statutory applicability.
8. Buyer assay adjustment accounting and tax treatment.
9. Fiscal provider API, sandbox and adjustment capabilities.
10. Analyzer interface specifications and vendor access.
11. Biometric hardware and attendance interface.
12. Currency conversion and banking procedures.
13. Opening balances and historical migration boundary.
14. Report formats, KPI definitions and acceptance owners.
15. Hosting capacity, connectivity and deployment model.
16. Approved budget and target deployment milestones (site-specific, maintained privately).
17. Bar regeneration scope.
18. Treatment and ownership of other recovered metals.

## Mandatory end-to-end acceptance suite

- UAT-01: Branch purchase reaches refinery with complete genealogy and reconciled stock/GL.
- UAT-02: Declared versus verified purity difference triggers controlled exception.
- UAT-03: Multiple samples and purities in one assay lot.
- UAT-04: Batch reconciles inputs, chemicals, outputs, recoverables and losses.
- UAT-05: Recoverable re-entry without duplicate consumption.
- UAT-06: Unique finished bar and final assay/quality release.
- UAT-07: Lower buyer assay produces approved negative financial adjustment.
- UAT-08: Higher buyer assay produces approved positive financial adjustment.
- UAT-09: Supported fiscal adjustments reconcile; retries are idempotent.
- UAT-10: Two same-day USD transactions with different authorized exchange rates reconcile correctly.
- UAT-11: Attendance through payroll and authorized cash payment reconciliation.
- UAT-12: Unauthorized modifications and approval bypasses are rejected.
- UAT-13: Toll refining, ownership isolation, custody handover, partial allocations and release do not consume customer assets as company-owned inventory.
- UAT-14: Cancellation, concurrent allocation, clean install, upgrade migration and regression testing.

## Scope boundaries

Industrial machine control, analyzer manufacture/maintenance, hardware procurement/installation, public portals, jewellery manufacturing, full historical transaction migration, custom offline apps and unlisted regulatory integrations are excluded by default. Direct analyzer integrations and bar regeneration require approval. Site-specific commercial terms and support commitments remain outside this public product backlog.

## Release gates

Verify dependency metadata, Python/runtime compatibility, module and controller packaging, clean install and upgrade migration at exact head; role-aware navigation and analytics; CI, permission and concurrency tests; documented onboarding and successful first use; UAT and reconciliation evidence. No claim of deployment readiness from documentation alone.
