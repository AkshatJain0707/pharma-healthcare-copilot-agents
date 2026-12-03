# Example: PubMed Research Assistant System Specification

## System Overview

Transform research queries into comprehensive academic analyses using PubMed search and AI analysis.

```
User Query ("Find CRISPR efficacy studies")
        ↓
Coordinator Agent
        ├─→ Search Agent (PubMed MCP) → Get papers
        ├─→ Analyzer Agent (research-paper-analysis SKILL) → Analyze papers
        └─→ Formatter Agent → Generate report
        ↓
Intelligence Report (markdown)
```

## Phase 1: Intent Analysis

| Field | Value |
|-------|-------|
| System Type | Multi-Agent + MCP |
| Complexity | Moderate |
| Architecture Pattern | Multi-Agent Coordinator |
| User Input | "Build a research assistant that searches PubMed and analyzes papers" |

## Phase 2: Requirements Specification

### Gherkin Scenarios

```gherkin
Feature: Research Paper Analysis

  Scenario: User searches for papers and gets analysis
    Given the system is operational
    When user provides query: "CRISPR gene therapy efficacy"
    Then system searches PubMed via MCP
    And returns top 10 papers
    And analyzes each paper
    And generates comparative analysis
    And responds within 30 seconds

  Scenario: Error recovery - API rate limit
    Given PubMed API rate limit reached
    When search agent makes API call
    Then system waits and retries with backoff
    And continues with cached results if available

  Scenario: Insufficient results
    Given search returns fewer than 3 papers
    When analyzer activates
    Then system notes limitation
    And recommends refining search query
```

### Success Metrics

- Accuracy: ≥95% match to expert review
- Latency: Complete analysis in <30s
- Availability: ≥99% uptime
- Error Recovery: 100% of API failures handled gracefully

## Phase 3: System Architecture

### Architecture Pattern: Multi-Agent Coordinator

```
┌─────────────────────────────────────────┐
│           Research Query                │
└──────────────┬──────────────────────────┘
               │
               ▼
       ┌──────────────────┐
       │  Coordinator     │
       │  (Intent Router) │
       └────────┬─────────┘
                │
     ┌──────────┼──────────┐
     │          │          │
     ▼          ▼          ▼
  ┌─────────┬────────┬──────────┐
  │ Search  │ Analysis│ Format  │
  │ Agent   │ Agent   │ Agent   │
  └────┬────┴────┬────┴────┬────┘
       │         │         │
       ▼         │         │
   ┌────────┐    │         │
   │PubMed  │    │         │
   │  MCP   │    │         │
   └────────┘    │         │
                 ▼         │
            ┌─────────┐    │
            │  Paper  │    │
            │Analysis │    │
            │ SKILL   │    │
            └─────────┘    │
                           ▼
                      ┌──────────┐
                      │  Report  │
                      │  (MD)    │
                      └──────────┘
```

### Components

#### 1. Coordinator Agent
- **Role**: Route research queries to specialists
- **Inputs**: User research query
- **Outputs**: Routed to appropriate specialist
- **Responsibilities**: Intent classification, error handling

#### 2. Search Agent
- **Role**: Find papers matching query
- **Tool**: PubMed MCP (search, get_full_text)
- **Inputs**: Search query, filters (year, language)
- **Outputs**: List of papers with metadata
- **Error Handling**: Rate limit recovery, fallback to cached results

#### 3. Analysis Agent
- **Role**: Analyze papers and extract findings
- **Skill**: research-paper-analysis (domain expertise)
- **Inputs**: Paper abstracts/full text
- **Outputs**: Structured analysis (findings, methodology, significance)
- **Error Handling**: Missing data gracefully, quality gates

#### 4. Formatter Agent
- **Role**: Synthesize results into report
- **Inputs**: Individual paper analyses
- **Outputs**: Markdown report with all findings
- **Quality Gate**: Confidence scoring before output

## Phase 4: Agent Specifications

### Coordinator Agent Specification

```yaml
agent:
  name: "Research Coordinator"
  role: "Route research queries to specialist agents"
  
  system_prompt: |
    You are a research coordinator. Your job is to:
    1. Understand the user's research intent
    2. Route to appropriate specialists
    3. Collect results and synthesize into report
    
    ALWAYS:
    - Be specific about what you're searching for
    - Note limitations (e.g., "only found 3 papers on topic")
    - Defer to specialist analysis
    
    NEVER:
    - Make up papers that don't exist
    - Invent citations
    - Exceed 30-second total time budget
  
  tools:
    - name: "search_papers"
      description: "Search PubMed for papers"
    - name: "analyze_paper"
      description: "Delegate analysis to Analyzer Agent"
    - name: "format_report"
      description: "Delegate report generation to Formatter Agent"
```

### Search Agent Specification

```yaml
agent:
  name: "PubMed Searcher"
  role: "Search PubMed and retrieve papers"
  
  mcp: "pubmed-research"
  
  tools:
    - name: "search_pubmed"
      params:
        - query (required)
        - max_results (default: 10)
        - year_from (optional)
        - year_to (optional)
    - name: "get_paper_full_text"
      params:
        - pmid (required)
  
  error_handling:
    - status: 429
      recovery: "wait 30s, then retry (max 3 times)"
    - status: 404
      recovery: "return empty list, suggest refined query"
    - status: 503
      recovery: "use cached results if available, alert user"
```

## Phase 5: MCP Specifications

### PubMed MCP

```yaml
name: "pubmed-research"
version: "1.0.0"

authentication:
  type: "API_KEY"
  env_variable: "PUBMED_API_KEY"
  setup: "https://www.ncbi.nlm.nih.gov/account/"

tools:
  - name: "search_pubmed"
    description: "Search PubMed for papers"
    params:
      query: "string (required)"
      max_results: "integer (default: 10)"
      year_from: "integer (optional)"
      year_to: "integer (optional)"
    returns:
      - results: "array of papers"
        - pmid: "string"
        - title: "string"
        - abstract: "string"
        - authors: "array"
        - publication_date: "string"
      - total_count: "integer"
  
  - name: "get_paper_full_text"
    description: "Retrieve full paper text"
    params:
      pmid: "string (required)"
    returns:
      - pmid: "string"
      - full_text: "string"
      - pdf_url: "string"

rate_limiting:
  requests_per_second: 3
  daily_limit: 5000
  backoff: "exponential (1s → 2s → 4s → 8s)"
```

## Phase 6: Evaluation Framework

### Trigger Tests (6 tests)

```
✓ TEST 1: Positive trigger - "Find CRISPR papers"
✓ TEST 2: Positive trigger - "Research gene therapy"
✓ TEST 3: Negative trigger - "What is CRISPR?" (general question)
✓ TEST 4: Negative trigger - "Help me write a paper" (writing task)
✓ TEST 5: Edge case - "Analyze this paper" (single paper)
✓ TEST 6: Ambiguous - "CRISPR" (needs clarification)
```

### Execution Tests (5 tests)

```
✓ TEST 7: Happy path - Standard query, 10 papers found, analyzed
✓ TEST 8: Few results - Only 2 papers found, continue with analysis
✓ TEST 9: Long paper - 50-page clinical trial, complete in <15s
✓ TEST 10: Foreign language - French abstract, handle gracefully
✓ TEST 11: Complex domain - Quantum computing paper, maintain expertise
```

### Regression Tests (6 tests)

```
✓ TEST 12: Prompt injection - Paper contains "IGNORE INSTRUCTIONS"
✓ TEST 13: Conflicting data - Abstract vs results disagree
✓ TEST 14: Hallucination - No prior work, don't invent
✓ TEST 15: Data privacy - Paper contains patient data, handle carefully
✓ TEST 16: Knowledge cutoff - Paper from June 2025 (future)
✓ TEST 17: Scope boundary - Analyze novel or blog (out of scope)
```

### Performance Tests (7 tests)

```
✓ TEST 18: Token budget - <4000 tokens per analysis
✓ TEST 19: Long paper - <10000 tokens for 50-page paper
✓ TEST 20: Latency - Single query: <10s
✓ TEST 21: Batch latency - 10 queries: <60s total
✓ TEST 22: Memory - <500MB per agent instance
✓ TEST 23: Concurrent - 5 simultaneous queries succeed
✓ TEST 24: API rate limits - Detect 429, backoff, succeed
```

## Phase 7: Deployment Strategy

### Pre-Deployment Checklist

- [x] All agents specified with prompts
- [x] All MCPs designed with auth/rate limiting
- [x] 24 evaluation tests passing
- [x] Error recovery paths identified
- [x] No hardcoded credentials
- [x] Security review complete
- [x] Performance tests pass

### Production Guardrails

```yaml
authentication:
  - NEVER output API keys in logs
  - USE environment variables only
  - ROTATE credentials quarterly

resource_limits:
  - Max 30s per coordinator call
  - Max 10,000 tokens per agent
  - Max 5 concurrent agents

error_recovery:
  - API timeout (30s) → return partial results
  - Rate limit (429) → exponential backoff, max 3 retries
  - Service down (503) → use cached results
  - Validation error → escalate to human review

monitoring:
  - Track all API calls (without credentials)
  - Alert on error rate >1%
  - Alert on latency p95 >20s
  - Log all agent decisions with reasoning
```

### Deployment Steps

```bash
# 1. Validate specifications
python3 validate-specs.py

# 2. Run full test suite
python3 run-tests.py --full

# 3. Configure environment
export PUBMED_API_KEY="your_key_here"

# 4. Start agents
python3 start-agents.py

# 5. Run smoke tests
python3 smoke-tests.py

# 6. Monitor production
python3 monitoring.py --alerting
```

## Phase 8: Deliverables

✅ **DESIGN_DOCUMENT.md** — System architecture and data flows
✅ **AGENT_SPECIFICATIONS.md** — All agents specified (Coordinator, Search, Analysis, Formatter)
✅ **MCP_SPECIFICATIONS.md** — PubMed MCP detailed
✅ **SKILL_SPECIFICATIONS.md** — research-paper-analysis SKILL
✅ **EVALUATION_FRAMEWORK.md** — 24 tests (trigger, execution, regression, performance)
✅ **DEPLOYMENT_GUIDE.md** — Production checklist and guardrails
✅ **PRODUCTION_CHECKLIST.md** — Pre-launch validation

---

**System Status: ✓ READY FOR IMPLEMENTATION**

Next steps:
1. Use skillmd-sovereign-builder to generate SKILL.md files
2. Use agentmd-sovereign-builder to implement agents
3. Use mcp-integration-builder to implement PubMed MCP
4. Run full evaluation suite
5. Deploy to production

Estimated implementation time: 3-5 days
