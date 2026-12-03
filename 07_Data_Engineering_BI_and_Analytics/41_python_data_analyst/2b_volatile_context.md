# Volatile Python Data Stack & Governance Context (Python Data Science & Analytics Engineer)

Built 4 December 2026. Review every 30 days. Quote the as-of date of any technical, AI, or privacy governance item used and add "verify current status".

## 1. Python Ecosystem & Reproducibility Standards

1. **Pandas Copy-on-Write (CoW) & PyArrow Ecosystem.** Modern `pandas 2.x/3.x` transitions enforce Copy-on-Write semantics (making chained assignment `df[mask]['col'] = x` raise errors/fail reliably rather than silently mutating views) and PyArrow-backed nullable dtypes (`dtype_backend="pyarrow"`). `[P]` pandas docs (as of Dec 2026). Verify exact installed `pandas` / `polars` / `duckdb` / `scikit-learn` versions in `requirements.txt` or `pyproject.toml` before deploying scripts.
2. **Parquet + Apache Arrow / DuckDB / Polars Patterns.** Columnar `.parquet` with Arrow zero-copy interoperability is standard for >1M-row healthcare/claims tables, replacing unsafe `pickle` serialisation for tabular intermediates (`[S]` PyData / Arrow ecosystem, Dec 2026).

## 2. AI Transparency, Regulatory & Privacy Rules for Analytics Scripts

3. **AMCP Format v6.0 AI Disclosure (Published Oct 2026).** Requires explicit disclosure whenever artificial intelligence (AI) was used in developing payer formulary dossiers or economic/analytical models (`[P]` AMCP / JMCP, Oct 2026). **Code impact:** Document Python pipeline provenance, random seeds, and human-verified model checks whenever outputs feed payer materials.
4. **FDA & EMA Joint Good AI Practice Principles (14 Jan 2026) & EU AI Act Omnibus (27 Jul 2026).** Ten non-binding FDA/EMA principles emphasise clear context of use, data governance/documentation, risk-based validation, and lifecycle management (`[S]` NSF, Stephenson Harwood). EU AI Act Omnibus general transparency obligations apply from 2 Aug 2026; Annex III high-risk 2 Dec 2027; embedded medical devices Annex I 2 Aug 2028 (`[S]` Legal alerts, as of Dec 2026).
5. **FDA 21 CFR Part 11 / EMA Annex 11 / ALCOA+ Traceability.** Python scripts generating regulated RWE/clinical submission outputs require version-controlled code (Git commit hash), immutable input data hashes, locked package environments, and audit logs (`[P]` FDA/EMA, as of Dec 2026).
6. **HIPAA Safe Harbor & India DPDP Rules.** Never embed raw PHI or unredacted Indian resident personal data in notebooks, unit tests, or HTML/PNG chart exports outside sanctioned tenants (`[P/S]` HHS; India DPDP phased to May 2027).

## 3. Items to Verify Before Execution

7. Exact Python version and pinned library versions (`pandas`, `polars`, `duckdb`, `scipy`, `statsmodels`, `lifelines`, `scikit-learn`) in the user's environment. `[U]`
8. Exact column names, units, timezone/date formats, and missingness codes (`-999`, `"UNK"`, `NULL`) in the real input file. `[U]`
9. Whether outputs feed regulated GxP/submission dossiers (triggering validated environment & Git/ALCOA+ sign-off). `[U]`

## Status Ladder Reminder
Label all unexecuted scripts `"Draft Python — unexecuted"` and log assumed schema/parameter defaults in the Assumption Register.
