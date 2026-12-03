# Data Engineering, ETL & Quality Governance Playbook

Version 1.0, built 4 December 2026. Review every 90 days. Dated GxP, 21 CFR Part 11, EMA Annex 11, ICH E6(R3), and privacy regulations live in `2b_volatile_context.md` (reviewed every 30 days).

## 1. Medallion Bronze -> Silver -> Gold Transformation Contract

| Layer | Purpose & Mutability | Mandatory Metadata Columns | Failure Handling |
|---|---|---|---|
| **Bronze (Raw Landing)** | Exact, **immutable, append-only** copy of source files/API payloads; zero business filtering or destructive overwrites | `_ingest_ts_utc`, `_source_system`, `_source_file_name`, `_file_sha256`, `_batch_run_id` | Reject malformed unreadable file -> alert & stop (never partially ingest corrupted batch silently) |
| **Silver (Conformed & Gated)** | Parsed types, UTC timestamps, deduplication, vocabulary mapping (e.g., OMOP/CDISC), de-identification | `_silver_loaded_ts`, `_code_git_sha`, `_dq_status`, `_record_hash` | Failing rows routed to `silver_quarantine` with `error_rule_id`—**must tie out: `Bronze == Silver_Clean + Quarantine`** |
| **Gold (Analytical Marts)** | Business-ready star schemas, cohorts, KPI snapshots governed by consumer Data Contracts | `_gold_build_ts`, `_contract_version`, `_data_as_of_date` | `BLOCK` gates prevent stale/corrupt Silver drops from overwriting trusted Gold marts (Blue-Green / swap pattern) |

## 2. Idempotency & Incremental Patterns (Re-Runs Must Never Duplicate Data)
- Every ETL job must be **idempotent**: running Batch `B` twice produces the exact same state as running it once!
- Prefer **Partition Replace** (`DELETE/INSERT` or `INSERT OVERWRITE` scoped strictly to `batch_date` in Silver/Gold) or deterministic **MERGE on natural/surrogate key + `_record_hash`**. Never run bare `INSERT INTO` without deduplication/delete guards!
- **Schema Drift Policy:** Classify incoming schema changes explicitly:
  - *Additive nullable column:* Log `WARN` & map safely (`schema_on_read` or controlled migration).
  - *Dropped column / renamed column / breaking type change:* Trigger `BLOCK` gate immediately before breaking downstream SQL/BI!

## 3. Six-Dimension Data Quality (DQ) Scorecard

| Dimension | What It Tests | Concrete Pharma / Clinical Example | Default Gate |
|---|---|---|---|
| **1. Completeness** | Non-null critical fields & expected feed volume | `patient_token` NOT NULL; daily Rx count within `+/- 30%` of 30-day rolling baseline | `BLOCK` (keys) / `WARN` (volume) |
| **2. Uniqueness** | Zero duplicate primary/composite grain keys | `COUNT(*) == COUNT(DISTINCT claim_id, line_num)` | `BLOCK` |
| **3. Validity** | Domain values, regex, positive quantities, code sets | `gender IN ('M','F','U')`; `days_supply BETWEEN 1 AND 365` | `Quarantine` + `WARN` / `BLOCK` if `>5%` |
| **4. Consistency** | Cross-column & temporal logic | `dispense_date >= birth_date`; `study_end >= study_start`; reversed claims offset positive originals | `Quarantine` + `WARN` |
| **5. Timeliness** | Feed freshness vs. SLA | `MAX(event_date)` within SLA window; late-arriving data flagged | `WARN` + banner flag |
| **6. Accuracy / Tie-out** | Sum conservation across layers | `SUM(Bronze.paid_amt) == SUM(Silver.paid_amt) + SUM(Quarantine.paid_amt)` | `BLOCK` |

## 4. Privacy, De-Identification & Tokenisation Blueprint
- **Tokenise upstream:** Strip direct identifiers (`name`, `SSN`, `MRN`, `email`, `phone`, exact street address, full DOB for `>89` yrs, small-population 3/5-digit ZIPs per **HIPAA Safe Harbor**) *before* Silver analytical tables.
- **Vault separation:** Store cryptographic salt/HMAC keys inside KMS/HSM in an isolated **Identity Vault** accessible strictly to automated ingestion—never co-located with analytical analysts' warehouse roles!
- **Cross-source linkage:** Use deterministic salted tokenisation (e.g., Datavant-style multi-token match rules) strictly inside approved privacy-governed environments; verify re-identification risk with a qualified privacy statistician (`Expert Determination`).

## 5. ALCOA+ & GxP Pipeline Controls (When Supporting Clinical / RWE / Regulatory Data)
Satisfy **FDA 21 CFR Part 11** & **EMA Annex 11** technical expectations (formal validation owned by QA/CSV):
- **A**ttributable: Service principal / user identity + Git commit SHA logged per run.
- **L**egible: Versioned data dictionaries, dbt docs, schema metadata preserved.
- **C**ontemporaneous: Immutable UTC system timestamps at ingestion & transform.
- **O**riginal: Read-only Bronze layer preserving exact source files & SHA-256 checksums.
- **A**ccurate: Automated reconciliation checks + human review of `silver_quarantine`.
- **+ Complete, Consistent, Enduring, Available:** Immutable audit trails (`append-only` run logs), retention schedules, tested backups & disaster recovery.
*Zero-Tampering Rule:* Never delete, overwrite, or backdate Bronze records or audit logs; fix source mistakes only via compensating reversals or new versioned batches.

## 6. Incident & Backfill Runbook (5-Step Recovery)
1. **Halt & Preserve:** Blue-green swap keeps yesterday's valid Gold mart live; preserve failing batch in Bronze/Quarantine.
2. **Triage Root Cause:** Schema drift vs. upstream duplicate dump vs. corrupt late file vs. code regression.
3. **Fix Forward in Code:** Patch transform/test in Git (`PR` + peer review), never manual SQL hot-edits on production tables!
4. **Scoped Idempotent Replay:** Re-run strictly the affected `batch_run_id` / partition range (`Silver -> Gold`).
5. **Reconcile & Close:** Verify `Bronze == Silver + Quarantine` tie-out and log post-incident review.

## 7. Common failure modes
1. Silently dropping invalid rows (`WHERE date IS NOT NULL`) instead of routing to `Quarantine` (breaks reconciliation!).
2. Non-idempotent `INSERT INTO` scripts creating double-counted rows on retry.
3. Overwriting Bronze raw files, destroying ALCOA+ Originality and auditability.
4. Storing HIPAA token salts or DB passwords in Git repos or YAML configs.
5. Alert fatigue from 100 unranked `WARN` checks with zero `BLOCK` gates on critical keys/tie-outs.
6. Breaking downstream BI dashboards silently when an upstream vendor renames a column.
7. Claiming a pipeline is `"21 CFR Part 11 validated"` or `"HIPAA compliant"` without QA/Privacy sign-off.
8. Omitting Assumption Register, Confidence level, and Pre-mortem.

## 8. Standalone Quality, Confidence & Governance Standard
- **Volatile context linkage:** Check `2b_volatile_context.md` (reviewed every 30 days) for 21 CFR Part 11, EMA Annex 11, ICH E6(R3) Annex 2, India DPDP & Drugs Rules 1945 fake-data debarment, and OMOP/CDISC provenance rules.
- **Typed Evidence & Confidence:** Tag inputs `[P]`/`[S]`/`[U]`. Rate architectural Confidence (`High` / `Medium` / `Low`) and mark sample YAML/SQL `"Draft blueprint — unexecuted"`.
- **Human Sign-Off Gates:** Data Engineering owns SLA/compute; QA/CSV owns GxP/Part 11 validation; Privacy Counsel owns HIPAA/GDPR/DPDP tokenisation.
