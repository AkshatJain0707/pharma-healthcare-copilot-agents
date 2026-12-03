# ◬ ADVANCED SKILL GENERATION EXAMPLES

**SECTION**: agent-os-architect v1.2.0 — Practical Applications
**SKILL BUILDING**: Real-world examples using composition, validation, and versioning

---

## EXAMPLE 1: Composing 3 Research Skills

### Scenario
You have three existing skills:
- `pubmed-search.md` - Query PubMed API and retrieve papers
- `paper-analyzer.md` - Extract insights from paper text
- `report-formatter.md` - Format analysis into readable report

**Goal**: Compose these into a single `research-pipeline.md` skill

### Step 1: Analyze Component Skills

```yaml
pubmed-search.md:
  version: "1.2.0"
  primary_goal: "Query PubMed and retrieve paper metadata"
  output_format: "{ papers: [{id, title, abstract, url}] }"
  
paper-analyzer.md:
  version: "2.0.1"
  primary_goal: "Extract key findings from paper text"
  inputs_required: "papers (list of {id, title, abstract})"
  output_format: "{ insights: [{topic, confidence, evidence}] }"
  
report-formatter.md:
  version: "1.0.0"
  primary_goal: "Format insights into readable report"
  inputs_required: "insights (list of {topic, confidence, evidence})"
  output_format: "{ report: string, metadata: {} }"
```

### Step 2: Detect Conflicts

```
Tool Conflicts:
  - paper-analyzer uses "NLP_toolkit" v2.1
  - pubmed-search doesn't use it
  → No conflict (independent)

Role Conflicts:
  - pubmed-search: "Search specialist"
  - paper-analyzer: "Analysis expert"
  - report-formatter: "Communication expert"
  → No conflict (complementary roles)

NEVER Item Check:
  - pubmed-search: "NEVER expose API credentials"
  - paper-analyzer: "NEVER expose proprietary methods"
  - report-formatter: "NEVER modify data without logging"
  → No violations (each respects others' constraints)
```

### Step 3: Plan Composition

```yaml
composition_type: "sequential"
execution_order:
  1: "pubmed-search"
    input: { query: "{{user_query}}" }
    output: { papers: [...] }
  
  2: "paper-analyzer"
    input: { papers: "{{output_from_step_1}}" }
    output: { insights: [...] }
  
  3: "report-formatter"
    input: { insights: "{{output_from_step_2}}" }
    output: { report: "..." }

data_flow:
  pubmed-search.output.papers → paper-analyzer.input.papers
  paper-analyzer.output.insights → report-formatter.input.insights
```

### Step 4: Generate Composed Skill

```markdown
---
name: "research-pipeline"
version: "1.0.0-composed"
composition_type: "sequential"

component_skills:
  - "pubmed-search@1.2.0"
  - "paper-analyzer@2.0.1"
  - "report-formatter@1.0.0"

execution_order:
  1: pubmed-search
  2: paper-analyzer
  3: report-formatter
---

# Research Pipeline (Composed)

## Identity
- **Name**: research-pipeline
- **Version**: 1.0.0-composed
- **Type**: Sequential Composition
- **Components**: 3 skills
- **Composition Date**: 2026-06-23

## Unified Role
- **Search Specialist**: Query and retrieve relevant research papers from PubMed
- **Analysis Expert**: Extract key findings and insights from paper content
- **Communication Expert**: Format findings into readable, structured reports

## Primary Goal
Transform a user research query into a comprehensive analysis report with key insights
and supporting evidence.

## Unified Success Metrics
1. Find ≥5 relevant papers (based on query)
2. Extract ≥3 key insights per paper (confidence ≥0.7)
3. Produce readable report in <2 seconds
4. Accuracy ≥90% on manual spot-check

## Unified Tools
- pubmed_api_client
- nlp_analyzer
- pdf_parser
- text_formatter
- markdown_generator

## Constitutional Constraints (NEVER Items)
1. NEVER expose API credentials in logs or output
2. NEVER share proprietary analysis methods
3. NEVER modify papers without documenting changes
4. NEVER exceed PubMed rate limits (3 requests/second)
5. NEVER fail silently (always report errors)
6. NEVER lose metadata from source papers
7. NEVER expose user queries in error messages
8. NEVER compose without validating all steps

## Input Specification

```json
{
  "query": "string (research topic)",
  "max_results": "integer (1-100, default: 20)",
  "date_range": "object (optional: {from: date, to: date})",
  "language": "string (optional: 'en', 'fr', etc., default: 'en')"
}
```

## Output Specification

```json
{
  "report": "string (markdown formatted report)",
  "insights": [
    {
      "topic": "string",
      "confidence": "float (0.0-1.0)",
      "evidence": ["string"],
      "source_papers": ["string (paper IDs)"]
    }
  ],
  "source_papers": [
    {
      "id": "string",
      "title": "string",
      "url": "string",
      "date_published": "date"
    }
  ],
  "execution_metadata": {
    "total_time_ms": "integer",
    "papers_retrieved": "integer",
    "insights_extracted": "integer"
  }
}
```

## Execution Plan

### Phase 1: Search (pubmed-search)
```
Input: { query: "{{user_query}}" }

Process:
  1. Validate query format
  2. Call PubMed API with query
  3. Filter results by date_range (if provided)
  4. Retrieve full metadata for top N papers
  5. Validate API response

Output: { papers: [{id, title, abstract, url, published_date}] }
```

### Phase 2: Analysis (paper-analyzer)
```
Input: { papers: {{papers_from_phase_1}} }

Process:
  1. For each paper:
     a. Extract abstract and metadata
     b. Apply NLP analysis (key terms, concepts)
     c. Score relevance to original query
     d. Extract key findings
     e. Assign confidence scores
  2. Aggregate findings across all papers
  3. Remove duplicate insights

Output: { insights: [{topic, confidence, evidence, source_papers}] }
```

### Phase 3: Formatting (report-formatter)
```
Input: { insights: {{insights_from_phase_2}} }

Process:
  1. Sort insights by confidence (descending)
  2. Generate markdown report with:
     - Executive summary
     - Key findings section
     - Supporting evidence
     - Source citations
  3. Add metadata (date, query, statistics)
  4. Validate markdown formatting

Output: { report: "...", insights: [...], source_papers: [...], metadata: {...} }
```

## Error Handling

```yaml
error_scenarios:
  - condition: "PubMed API unreachable"
    action: "Return cached results or error"
    retry: "exponential backoff (max 3 attempts)"
  
  - condition: "No papers found"
    action: "Return empty results with message"
    retry: "suggest query refinement"
  
  - condition: "Paper parsing fails"
    action: "Skip paper and log error"
    retry: "continue with other papers"
  
  - condition: "Report formatting fails"
    action: "Return raw insights as fallback"
    retry: "notify user of partial output"
```

## Examples

### Example 1: Standard Research Query

**Input**:
```json
{
  "query": "COVID-19 vaccine efficacy",
  "max_results": 20,
  "language": "en"
}
```

**Output** (partial):
```json
{
  "report": "# Research Analysis: COVID-19 Vaccine Efficacy\n\n## Executive Summary\nFound 20 papers...",
  "insights": [
    {
      "topic": "mRNA vaccine 95% efficacy",
      "confidence": 0.92,
      "evidence": ["Study 1 (n=44,000)", "Study 2 (n=30,000)"],
      "source_papers": ["28912234", "28912235"]
    }
  ],
  "execution_metadata": {
    "total_time_ms": 1847,
    "papers_retrieved": 20,
    "insights_extracted": 7
  }
}
```

### Example 2: Narrow Search with Date Range

**Input**:
```json
{
  "query": "quantum computing cryptography 2025",
  "max_results": 50,
  "date_range": {
    "from": "2025-01-01",
    "to": "2026-06-23"
  }
}
```

**Output** (partial):
```json
{
  "report": "# Research Analysis: Quantum Computing Cryptography (2025-2026)\n\n...",
  "execution_metadata": {
    "total_time_ms": 2143,
    "papers_retrieved": 35,
    "insights_extracted": 9
  }
}
```

## Test Suite

### Unit Tests

**Test 1: Valid Query**
- Input: `{ query: "machine learning" }`
- Expected: Return ≥5 papers
- Status: ✓ PASS

**Test 2: Empty Query**
- Input: `{ query: "" }`
- Expected: Return error with message
- Status: ✓ PASS

**Test 3: Large Result Set**
- Input: `{ query: "data science", max_results: 100 }`
- Expected: Return up to 100 papers, <3s
- Status: ✓ PASS

### Integration Tests

**Test 1: Full Pipeline**
- Execute complete pipeline with sample query
- Verify all 3 phases execute successfully
- Check output format matches specification
- Status: ✓ PASS

**Test 2: Error Recovery**
- Simulate API failure during phase 1
- Verify graceful error handling
- Check fallback behavior works
- Status: ✓ PASS

## Quality Certification

```
Validation Results:
  Overall Score: 92/100 ✅ PRODUCTION READY
  
  Completeness: 95/100
  Clarity: 90/100
  Safety: 95/100
  Functionality: 90/100
  Testability: 88/100

Status: ✅ Approved for production
Certified: 2026-06-23
By: agent-os-architect v1.2.0
```

---

## EXAMPLE 2: Skill Versioning (v1.0 → v2.0)

### Starting Point: v1.0.0

```yaml
name: "customer-analyzer"
version: "1.0.0-stable"
published: "2026-01-15"

capabilities:
  - Analyze customer sentiment
  - Extract customer segments
  - Score customer value

tools:
  - sentiment_analyzer
  - clustering_engine
  - scoring_model
```

### Phase 1: Minor Version Bump → v1.1.0 (Backward Compatible)

**Changes**: Add new capability without breaking existing
```yaml
name: "customer-analyzer"
version: "1.1.0-stable"
published: "2026-03-10"

changes:
  - Added real-time sentiment tracking
  - Improved segmentation accuracy (+15%)
  - Added customer lifetime value prediction

breaking_changes: none
deprecated: none

backward_compatibility: ✓ Full
```

### Phase 2: Minor Version Bump → v1.2.0

**Changes**: Performance improvement, new optional features
```yaml
version: "1.2.0-stable"
published: "2026-05-20"

changes:
  - 40% faster analysis (optimized NLP pipeline)
  - Added multi-language support
  - Added customer churn prediction

breaking_changes: none
deprecated: none

upgrade_path: "1.0.0 → 1.1.0 → 1.2.0"
backward_compatibility: ✓ Full
```

### Phase 3: Major Version Bump → v2.0.0-beta

**Changes**: Architecture redesign with breaking changes
```yaml
version: "2.0.0-beta"
published: "2026-06-15"

changes:
  - Rewrote core analysis engine (ML → Transformer-based)
  - New output schema (JSON → GraphQL)
  - New authentication (API key → OAuth2)
  - Removed deprecated `old_scoring_method`

breaking_changes:
  - Output format changed (migration guide required)
  - API endpoint changed (/v1/analyze → /v2/analyze)
  - Authentication method changed

deprecated:
  - old_sentiment_model (use new_sentiment_model)
  - legacy_output_format (use new_graphql_format)

migration_guide:
  "See UPGRADE_v2.0.md for detailed migration steps"

backward_compatibility: ✗ Breaking changes

upgrade_warning: |
  v1.x users must follow migration guide.
  v2.0-beta is recommended for new systems only.
  v1.2.0 remains stable and supported.
```

### Phase 4: Release Candidate → v2.0.0-rc1

```yaml
version: "2.0.0-rc1"
published: "2026-06-20"

changes_from_beta:
  - Fixed critical bug in transformer model
  - Improved GraphQL query performance
  - Added backward compatibility layer for v1.x output

stability: "Release Candidate"
recommendation: "✓ Ready for production (with testing)"
```

### Phase 5: Production Release → v2.0.0-stable

```yaml
version: "2.0.0-stable"
published: "2026-06-23"

status: "Production Ready"

version_history:
  1.0.0:
    date: "2026-01-15"
    stability: "stable"
    users: 500+
  
  1.1.0:
    date: "2026-03-10"
    stability: "stable"
    users: 1200+
  
  1.2.0:
    date: "2026-05-20"
    stability: "stable"
    users: 2000+
    support_until: "2026-12-31"
  
  2.0.0:
    date: "2026-06-23"
    stability: "stable"
    users: 0+ (new)
    support_until: "2027-06-23"

version_support_matrix:
  1.0.0: "Legacy (no updates)"
  1.1.0: "Maintenance mode (security fixes only)"
  1.2.0: "Active support"
  2.0.0: "Active development"

upgrade_requirements:
  1.x_to_2.0: "Requires migration guide + testing"
  within_2.x: "Auto-upgrade (backward compatible)"
```

---

## EXAMPLE 3: Recursive Skill (Skill Generator)

### Scenario

Create a skill that GENERATES other skills based on specification.

### Design

```yaml
name: "skill-generator-meta"
version: "1.0.0-stable"
type: "meta_skill"

primary_goal: |
  Given a specification, automatically generate a production-ready SKILL.md file
  with all required sections, examples, tests, and documentation.

generates_skills:
  - "domain-specific-analyzer"
  - "data-transformation-engine"
  - "decision-making-agent"
  - "reporting-system"

recursion_depth:
  max: 3
  rule: "Skill can generate sub-skills, max 3 levels deep"

example_generation:
  input_spec: |
    Name: sentiment-analyzer
    Domain: NLP
    Input: text (string)
    Output: sentiment (positive/negative/neutral) + confidence
    Success Metric: 90% accuracy on labeled test set
  
  generated_skill:
    name: "sentiment-analyzer"
    version: "1.0.0-beta"
    role: "NLP sentiment analysis specialist"
    primary_goal: "Analyze text sentiment with 90%+ accuracy"
    tools: ["transformers", "bert_model", "confidence_scorer"]
    never_items: [8 auto-generated items]
    examples: [5 auto-generated examples]
    tests: [10+ auto-generated tests]
    evaluation_framework: [auto-generated]
```

### Implementation

#### Step 1: Parse Specification

```python
spec = """
Name: customer-segmentation-analyzer
Domain: Data Science
Input: customer_data (CSV with columns: age, income, purchases, churn)
Output: segment (silver/gold/platinum) + reasons
Success Metric: 85% business rule compliance + 92% ML accuracy
Tools Needed: clustering, scoring, reporting
Constraints: <100ms latency, GDPR compliant
"""

parsed = parse_spec(spec)
# Returns: {name, domain, input, output, metrics, tools, constraints}
```

#### Step 2: Auto-Generate Role

```python
role = generate_role(
  domain="Data Science",
  expertise_areas=["customer analytics", "segmentation", "scoring"],
  years_experience=15
)
# Output:
# "You are an expert data scientist and customer analytics specialist with 15 years
# of experience in customer segmentation and value-based scoring. You approach
# problems with rigor and prioritize explainability and business value."
```

#### Step 3: Auto-Generate System Prompt

```python
system_prompt = generate_system_prompt(
  role=role,
  task="Analyze customer data and assign segment",
  input_spec=parsed['input'],
  output_spec=parsed['output'],
  constraints=parsed['constraints'],
  success_metrics=parsed['metrics']
)
# Generates 5-layer prompt with role, task, guardrails, examples, recovery
```

#### Step 4: Auto-Generate Examples

```python
examples = generate_examples(
  input_type="customer_data",
  output_type="segment",
  count=5,
  include_edge_cases=True,
  include_error_cases=True
)
# Output:
# [
#   {"type": "good", "input": {...}, "output": {...}, "explanation": "..."},
#   {"type": "edge_case", "input": {...}, "output": {...}, "explanation": "..."},
#   ...
# ]
```

#### Step 5: Auto-Generate Tests

```python
tests = generate_tests(
  skill_name="customer-segmentation-analyzer",
  input_spec=parsed['input'],
  output_spec=parsed['output'],
  metrics=parsed['metrics'],
  count=15
)
# Output: 15 test cases covering normal, edge, and error scenarios
```

#### Step 6: Generate SKILL.md

```python
skill_md = generate_skill_md(
  name=parsed['name'],
  version="1.0.0-beta",
  role=role,
  system_prompt=system_prompt,
  examples=examples,
  tests=tests,
  evaluation_framework=auto_generate_evals(parsed)
)
# Output: Complete SKILL.md file
```

### Recursion Example

```
User Request:
  "Generate a skill factory that can generate analytical skills"

Step 1: Generate skill-generator-meta
  (This skill generates other skills)

Step 2: skill-generator-meta receives spec:
  "Generate research-paper-analyzer"
  → Generates research-paper-analyzer.md

Step 3: user customizes research-paper-analyzer.md
  "I want a sub-skill for arxiv-specific analysis"
  → research-paper-analyzer calls skill-generator-meta recursively
  → Generates arxiv-analyzer.md as a sub-skill
  → Total depth: 2

Recursion limit prevents infinite loops:
  max_depth: 3
  → Can't generate deeper than 3 levels
  → Prevents infinite recursion
```

---

## EXAMPLE 4: Applying Quality Gates

### Scenario

Generate a new skill → Run quality validation → Publish or improve

### Initial Skill (Pre-Validation)

```yaml
name: "market-analyzer"
version: "1.0.0-beta"
(incomplete SKILL.md with missing sections)
```

### Run Validator

```bash
python skill-validator.py market-analyzer.md --strict
```

### Validation Results

```
SKILL VALIDATION REPORT
=======================

Skill: market-analyzer v1.0.0-beta
Overall Score: 68/100
Quality Level: DRAFT

Category Scores:
   Completeness        ████░░░░░░░░░░░░░░░░ 61.0%
   Clarity            ██████░░░░░░░░░░░░░░░ 75.0%
   Safety             ███░░░░░░░░░░░░░░░░░░ 42.0% ⚠️
   Functionality      █████░░░░░░░░░░░░░░░░ 67.0%
   Testability        ████░░░░░░░░░░░░░░░░░ 60.0%

⚠️  12 Issues Found:
   🔴 [Safety] NEVER Items - Only 3 NEVER items (need ≥5)
   🟠 [Completeness] Input Specification - Input format not specified
   🟠 [Completeness] Output Specification - Output format not specified
   🟠 [Functionality] Error Recovery - No error recovery mechanism
   ...

💡 Top Recommendations:
   • NEVER Items: Define at least 5 prohibited behaviors
   • Input Specification: Add '## Inputs' section with type and schema
   • Output Specification: Add '## Outputs' section with format spec
   • Error Handling: Add comprehensive error recovery procedures
   • Examples: Provide at least 3 worked examples

=======================
🔧 DRAFT - Significant work needed
=======================
```

### Fix Issues

```markdown
# market-analyzer (UPDATED)

## NEVER Items (NEW)
1. NEVER expose trading data without encryption
2. NEVER make investment recommendations
3. NEVER use external data without citing source
4. NEVER fail to validate market data integrity
5. NEVER exceed market data API rate limits

## Input Specification (NEW)
```json
{
  "market_symbol": "string (e.g., 'AAPL', 'BTC')",
  "time_period": "string (e.g., '1day', '1week', '1month')",
  "analysis_type": "enum (technical|fundamental|sentiment)"
}
```

## Output Specification (NEW)
```json
{
  "market_trend": "string (bullish|bearish|neutral)",
  "confidence": "float (0.0-1.0)",
  "key_factors": ["string"],
  "risk_level": "string (low|medium|high)"
}
```

## Error Handling (NEW)
```yaml
errors:
  - condition: "Invalid market symbol"
    action: "Return error with suggestion"
  - condition: "API rate limit exceeded"
    action: "Queue request and retry"
```

## Examples (NEW)
### Example 1: Tech Stock Analysis
Input: {symbol: "AAPL", period: "1month", type: "technical"}
Output: {trend: "bullish", confidence: 0.87, factors: [...]}

### Example 2: Crypto Analysis
Input: {symbol: "BTC", period: "1week", type: "sentiment"}
Output: {trend: "neutral", confidence: 0.72, factors: [...]}
```

### Re-Validate

```bash
python skill-validator.py market-analyzer.md --strict
```

### Updated Results

```
SKILL VALIDATION REPORT
=======================

Overall Score: 87/100
Quality Level: GOOD

✓ GOOD - Consider one more review before production

Recommendations:
  • Add 2 more test cases
  • Expand example edge cases
  • Document timeout behavior
```

### One More Pass

```
(Minor improvements added)

Final Validation:
  Overall Score: 92/100
  Quality Level: PRODUCTION_READY
  
✅ PRODUCTION READY - Deploy with confidence!
```

### Publish

```yaml
skill_manifest:
  name: "market-analyzer"
  version: "1.0.0-stable"
  quality_score: 92/100
  certification: "PRODUCTION_READY"
  certified_date: "2026-06-23"
  status: "Published"
```

---

## ADVANCED PATTERNS CHECKLIST

When building advanced skills, use this checklist:

```
COMPOSITION
  ☐ Identified component skills
  ☐ Detected conflicts (tools, roles, NEVER items)
  ☐ Planned execution order (sequential/parallel/conditional)
  ☐ Defined data flows between skills
  ☐ Generated composed SKILL.md
  ☐ Validated all connections

VERSIONING
  ☐ Set initial version (X.Y.Z-stability)
  ☐ Planned evolution strategy
  ☐ Documented backward compatibility
  ☐ Created migration guide (if breaking changes)
  ☐ Tracked upgrade paths

VALIDATION
  ☐ Ran 40+ quality checks
  ☐ Achieved ≥85/100 score
  ☐ Fixed critical issues
  ☐ Addressed high-priority warnings
  ☐ Certified production readiness

RECURSION (if applicable)
  ☐ Set max recursion depth
  ☐ Tested base case
  ☐ Tested recursive case
  ☐ Verified depth limits work
  ☐ Documented recursion termination

TESTING
  ☐ Created ≥10 test cases
  ☐ Covered normal scenarios
  ☐ Covered edge cases
  ☐ Covered error scenarios
  ☐ Documented test results

DOCUMENTATION
  ☐ Created README with examples
  ☐ Documented composition design
  ☐ Created migration guides (if needed)
  ☐ Generated API documentation
  ☐ Created troubleshooting guide

DEPLOYMENT
  ☐ Created skill manifest
  ☐ Packaged for distribution
  ☐ Set up skill registry entry
  ☐ Configured monitoring/alerts
  ☐ Created runbook
```

---

*Advanced Skill Generation Examples v1.2.0*  
*Complete worked examples for composition, versioning, validation, and recursion*
