# Volatile Warehouse & Healthcare Data Standards Context (SQL & Healthcare Warehouse Analyst)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any standard or compliance note used and add "verify current status".

## 1. Healthcare Common Data Models & RWE Standards

1. **OMOP CDM v5.4 (OHDSI).** Widely adopted standard relational schema harmonising disparate EHR and administrative claims into standardised clinical (`person`, `observation_period`, `visit_occurrence`, `condition_occurrence`, `drug_exposure`, `procedure_occurrence`, `measurement`) and vocabulary (`concept`, `concept_ancestor`, `concept_relationship`) tables using SNOMED, RxNorm, and LOINC (`[P/S]` OHDSI / IQVIA, as of Dec 2026). **SQL impact:** Always join via `concept_ancestor` or validated concept sets rather than unmapped raw `source_value` strings when querying OMOP, and account for `observation_period` continuous-enrolment windows!
2. **ICH M14 (RWD/Pharmacoepidemiology) & ICH E6(R3) Annex 2.** ICH M14 achieved FDA final guidance and EMA application in March 2026 (`[P]` FDA/EMA). ICH E6(R3) Annex 2 (decentralised, pragmatic, and RWD trials) is effective in the EU **15 January 2027** and published as FDA final guidance **December 2026** (`[P]` FDA, EMA, Federal Register). **SQL impact:** Queries supporting regulatory RWE require immutable SQL versioning, deterministic `ORDER BY` tie-breakers, documented exclusion counts, and ALCOA+ provenance.

## 2. Privacy, De-Identification & Regulated Warehouse Rules

3. **HIPAA Safe Harbor & Tokenised Data.** Under HIPAA Safe Harbor, 18 direct identifiers (including exact dates more specific than year for ages >89 or full dates in certain de-identified drops, 5-digit ZIPs where small population, MRNs, account numbers) are restricted (`[P]` HHS). Verify whether warehouse dates are date-shifted before computing age or exact interval days!
4. **India Digital Personal Data Protection (DPDP) Rules.** Phased implementation toward May 2027 with the Data Protection Board of India (DPBI) functional (`[S]` as of Dec 2026). Queries touching Indian patient or HCP personal data require purpose-limited access and zero unapproved exports.
5. **FDA 21 CFR Part 11 / EMA Annex 11 (GxP Warehouses).** Any SQL pipeline generating regulatory submission data or OMOP-derived external controls requires validated scripts, access controls, and complete audit trails (`[P]` eCFR / EMA, as of Dec 2026).

## 3. Modern Analytical SQL Engine Capabilities (Verify Tenant Version)

6. **Warehouse Dialect Evolution.** Snowflake, BigQuery, Databricks SQL, and DuckDB support `QUALIFY` for single-step window filtering (eliminating nested subqueries), whereas PostgreSQL and SQL Server (T-SQL) still require a CTE/subquery wrapper (`[P]` engine docs, Dec 2026). Verify exact tenant SQL engine version before deploying `QUALIFY`, `ASOF JOIN`, or `DIV0NULL`.

## 4. Items to Verify Before Execution

7. Exact live table names, column types (especially `DATE` vs. `TIMESTAMP` vs. `VARCHAR` dates), timezones, and date-shift offsets in the user's warehouse. `[U]`
8. Approved, clinically validated code lists (`ICD-10-CM`, `CPT/HCPCS`, `NDC`, `RxNorm`, `SNOMED`) for the disease/drug in scope. `[U]`
9. Whether the target query touches regulated GxP/submission tables requiring change-control ticket logging. `[U]`

## Status Ladder Reminder
Distinguish verified tenant schemas (`[P]`) from inferred placeholders (`[U]`) and never claim live query results without execution.
