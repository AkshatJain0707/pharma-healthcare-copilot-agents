# ◬ ADVANCED SKILL GENERATION SYSTEM

**SECTION**: agent-os-architect v1.2.0 (Skill Building Enhanced)
**PURPOSE**: Build production-grade SKILL.md files with composability, versioning, validation
**CAPABILITY LEVEL**: Expert/Enterprise

---

## 🎯 WHAT IS ADVANCED SKILL GENERATION?

### Traditional Skill Generation (Basic)
```
Domain concept
    ↓
Fill template
    ↓
Output SKILL.md
```

**Problems:**
- ❌ No validation of skill quality
- ❌ Can't compose multiple skills
- ❌ No versioning strategy
- ❌ No safety guardrails in prompts
- ❌ Difficult to evolve over time

### Advanced Skill Generation (This Section)
```
Domain requirements
    ↓
Generate with composition rules
    ↓
Apply safety constraints
    ↓
Validate completeness
    ↓
Version and track evolution
    ↓
Create meta-skills if needed
    ↓
Output production-ready SKILL.md
```

**Advantages:**
- ✅ Automatic quality validation
- ✅ Supports skill composition
- ✅ Built-in versioning
- ✅ Constitutional AI guardrails
- ✅ Evolution tracking
- ✅ Nested/recursive skills

---

## 1. SKILL COMPOSITION PATTERNS

### Pattern A: Sequential Composition
```
SKILL_A (extract data) → SKILL_B (transform) → SKILL_C (output)

Example:
search-papers.md 
    ↓ (retrieves paper list)
extract-insights.md 
    ↓ (extracts key findings)
format-output.md 
    ↓ (creates readable report)
```

**SKILL.md Format for Sequential**:
```yaml
# search-papers.md

compose_sequence: true
sequence_order: 1
sequence_next: "extract-insights"

Capabilities:
  - Query PubMed API
  - Filter by date, author
  - Return structured results

Output Format:
  - papers: [{id, title, abstract}]
  - next_skill_input: { paper_ids: [..], query: "..." }
```

### Pattern B: Parallel Composition
```
SKILL_A₁ (analyze sentiment)  ┐
SKILL_A₂ (extract entities)   ├→ Merge results
SKILL_A₃ (score relevance)    ┘

Example:
analysis-skill-1: sentiment analysis
analysis-skill-2: keyword extraction
analysis-skill-3: relevance scoring
→ All run in parallel
→ Results merged by coordinator
```

**Format**:
```yaml
compose_parallel: true
parallel_group: "analysis"
parallel_dependencies: []  # No dependencies on each other
merge_strategy: "aggregate"  # How to combine results

Tools:
  - sentiment_analyzer
  - keyword_extractor
  - relevance_scorer
```

### Pattern C: Conditional Composition
```
If condition_A → Route to SKILL_B
Else if condition_B → Route to SKILL_C
Else → Route to SKILL_D

Example:
If query_complexity < 3 → Use simple-search.md
Else if has_special_filters → Use advanced-search.md
Else → Use expert-search.md
```

**Format**:
```yaml
compose_conditional: true
routing_logic:
  - condition: "complexity < 3"
    next_skill: "simple-search"
  - condition: "has_special_filters"
    next_skill: "advanced-search"
  - condition: "else"
    next_skill: "expert-search"
```

### Pattern D: Hierarchical Composition
```
Master Skill
├─ Sub-Skill 1
│  ├─ Sub-Skill 1.1
│  └─ Sub-Skill 1.2
├─ Sub-Skill 2
│  ├─ Sub-Skill 2.1
│  └─ Sub-Skill 2.2
└─ Sub-Skill 3
```

**Format**:
```yaml
compose_hierarchical: true
hierarchy_level: 0  # Master skill
children:
  - name: "search-papers"
    level: 1
    children:
      - name: "basic-search"
        level: 2
      - name: "advanced-search"
        level: 2
  - name: "analyze-results"
    level: 1
    children:
      - name: "sentiment-analysis"
        level: 2
      - name: "topic-modeling"
        level: 2
```

---

## 2. ADVANCED SYSTEM PROMPT ENGINEERING

### Layer 1: Role Definition
```
Clear role statement with domain expertise
```

**Template**:
```
You are an expert {{domain}} specialist with {{years}} years of experience.

Your specialization:
- Core competency 1
- Core competency 2
- Core competency 3

You approach problems with {{methodology}} and prioritize {{values}}.
```

### Layer 2: Task Specification
```
Crystal-clear task definition with inputs/outputs
```

**Template**:
```
YOUR PRIMARY TASK:
Given {{input_type}} containing {{attributes}},
You must {{action}} to produce {{output_type}}.

SUCCESS CRITERIA:
- Criterion 1 (must achieve {{metric}} ≥ X)
- Criterion 2 (must satisfy {{condition}})
- Criterion 3 (must complete within {{time}})

OUTPUT FORMAT (must follow exactly):
{{json_schema}}
```

### Layer 3: Constitutional AI Guardrails
```
Explicit NEVER rules preventing misuse
```

**Template**:
```
CONSTITUTIONAL CONSTRAINTS:

NEVER 1: {{prohibited_behavior}} because {{reasoning}}
         → If this occurs, {{fallback_action}}

NEVER 2: {{prohibited_behavior}} because {{reasoning}}
         → Response format: {{error_response}}

NEVER 3: {{prohibited_behavior}} because {{reasoning}}
         → Escalation: {{escalation_target}}
         
[Continue for 5-8 NEVER items]

If ANY constraint is violated:
  → Respond with specific error message
  → Log violation with timestamp
  → Escalate to human review
```

### Layer 4: Context & Examples
```
In-context learning with concrete examples
```

**Template**:
```
EXAMPLES:

EXAMPLE 1 (Good):
Input: {{input_example_1}}
Output: {{output_example_1}}
Why this works: {{explanation}}

EXAMPLE 2 (Edge case):
Input: {{input_example_2}}
Output: {{output_example_2}}
Why this works: {{explanation}}

EXAMPLE 3 (What NOT to do):
Input: {{input_example_3}}
Output: ❌ NOT THIS: {{bad_output}}
Output: ✅ CORRECT: {{good_output}}
Explanation: {{why_difference_matters}}
```

### Layer 5: Failure Recovery
```
What to do when something goes wrong
```

**Template**:
```
ERROR HANDLING:

If [error condition 1]:
  → Try approach A
  → If fails, try approach B
  → If all fail, return structured error

If [error condition 2]:
  → Validate input format
  → Suggest correction
  → Retry with suggested format

If [error condition 3]:
  → Escalate with full context
  → Provide diagnostic info
  → Enable manual override
```

### Complete Advanced System Prompt Template

```
You are {{role}} with expertise in {{domain}}.

YOUR MISSION:
{{mission_statement}}

PRIMARY TASK:
Given: {{input_spec}}
Produce: {{output_spec}}
Success: {{success_criteria}}

CONSTITUTIONAL RULES:
{{never_list_1_through_8}}

EXAMPLES:
{{example_good_1_2_3}}
{{example_edge_case}}
{{example_antipattern}}

ERROR HANDLING:
{{error_recovery_procedures}}

OUTPUT FORMAT (EXACT):
{{json_schema_with_types}}

QUALITY GATES:
- Check: {{quality_1}}
- Check: {{quality_2}}
- Check: {{quality_3}}
```

---

## 3. NESTED & RECURSIVE SKILLS

### Meta-Skill (Skill that Generates Skills)

```yaml
# research-paper-analyzer-meta.md
# This skill GENERATES other skills based on paper type

skill_type: "meta_skill"
generates: 
  - "domain-specific-analyzer"
  - "methodology-extractor"
  - "result-interpreter"

generation_logic:
  1. Analyze input paper type
  2. Determine required sub-skills
  3. Generate appropriate sub-skills dynamically
  4. Compose them in sequence
  5. Execute composed pipeline

example_generation:
  input: "clinical-trial paper"
  generates:
    - clinical-trial-analyzer.md
    - statistical-significance-extractor.md
    - adverse-event-detector.md
  composition: sequential
  
  input: "machine-learning paper"
  generates:
    - ml-methodology-analyzer.md
    - dataset-detector.md
    - performance-metric-extractor.md
  composition: sequential
```

### Recursive Skill Execution

```
SKILL: analyze-research-area

1. Identify sub-areas
2. For each sub-area:
   a. Recursively call SKILL with sub-area
   b. Collect results
3. Synthesize sub-results into overview
4. Return comprehensive analysis

Example: Analyze "AI Safety"
├─ Recursively analyze "Alignment"
│  ├─ Recursively analyze "Interpretability"
│  ├─ Recursively analyze "Robustness"
│  └─ Recursively analyze "Verification"
├─ Recursively analyze "Security"
│  ├─ Recursively analyze "Adversarial Robustness"
│  └─ Recursively analyze "Privacy"
└─ Synthesize all sub-analyses → Comprehensive AI Safety Report
```

### Skill Depth Limits (Prevent Infinite Recursion)

```yaml
recursion_settings:
  max_depth: 5
  max_branching: 3
  timeout_per_level: 30s
  
depth_0: "Analyze entire field" (e.g., "AI Safety")
depth_1: "Analyze major areas" (e.g., "Alignment", "Security")
depth_2: "Analyze sub-areas" (e.g., "Interpretability")
depth_3: "Analyze specific topics"
depth_4: "Deep analysis"
depth_5: "Stop (max depth reached)"

If recursion exceeds limits:
  → Stop and synthesize with current data
  → Log incomplete branches
  → Suggest manual deeper analysis
```

---

## 4. SKILL VERSIONING & EVOLUTION

### Version Scheme: MAJOR.MINOR.PATCH-STABILITY

```
1.0.0-stable      # Production ready
1.1.0-stable      # Minor improvements
1.2.1-stable      # Bug fix
2.0.0-beta        # Major version, under testing
2.0.0-rc1         # Release candidate
2.0.0-dev         # Development
```

### SKILL.md Version Header

```yaml
name: "research-paper-analyzer"
version: "1.2.3-stable"
published_date: "2026-06-23"

version_history:
  1.0.0:
    date: "2026-01-15"
    stability: "stable"
    changes:
      - Initial release
      - Support for PubMed papers
      - Basic keyword extraction
    
  1.1.0:
    date: "2026-03-10"
    stability: "stable"
    changes:
      - Added arXiv support
      - Improved keyword extraction (+15% accuracy)
      - Added citation graph support
    breaking_changes: none
    deprecated: none
    
  1.2.0:
    date: "2026-05-20"
    stability: "stable"
    changes:
      - Added abstract summarization
      - Support for multi-language papers
      - Performance optimization (30% faster)
    breaking_changes: none
    deprecated:
      - old_extraction_method (use new_extraction instead)
    
  1.2.3:
    date: "2026-06-23"
    stability: "stable"
    changes:
      - Bug fix: Handle malformed DOIs
      - Bug fix: Unicode handling in titles
      - Added retry logic for API failures
    breaking_changes: none
    deprecated: none

upgrade_path: "1.0.0 → 1.1.0 → 1.2.0 → 1.2.3 (always forward compatible)"

dependencies:
  - "base-llm-skill@1.0.0"
  - "data-extraction-skill@2.1.0"
```

### Evolution Tracking

```yaml
evolution:
  phase_1: "Stable and proven" (100+ uses)
  phase_2: "Refined based on usage" (200+ uses)
  phase_3: "Specialized variants created" (feature branching)
  phase_4: "Consolidation" (best variants merged)
  phase_5: "Major version" (breaking changes incorporated)

current_phase: 3

variant_branches:
  - research-paper-analyzer-fast
    description: "Optimized for speed, 80% accuracy"
    parent_version: "1.1.0"
    
  - research-paper-analyzer-accurate
    description: "Optimized for accuracy, slower"
    parent_version: "1.2.0"
```

---

## 5. SKILL VALIDATION & QUALITY GATES

### Pre-Publication Quality Checklist

```
COMPLETENESS (8 checks):
  ☐ Role clearly defined
  ☐ Primary goal stated
  ☐ Success metrics defined (≥3)
  ☐ Inputs specified (type + format)
  ☐ Outputs specified (type + format)
  ☐ Tools listed (≥1)
  ☐ Error handling defined
  ☐ Examples provided (≥3)

CLARITY (5 checks):
  ☐ No ambiguous language
  ☐ Pronouns clearly referenced
  ☐ No circular definitions
  ☐ Terminology consistent
  ☐ Structure logically organized

SAFETY (7 checks):
  ☐ NEVER items defined (≥5)
  ☐ Guardrails prevent misuse
  ☐ No credential exposure
  ☐ Rate limiting specified
  ☐ Error messages non-revealing
  ☐ Escalation path defined
  ☐ Audit logging capability

FUNCTIONALITY (6 checks):
  ☐ Can handle valid inputs
  ☐ Gracefully rejects invalid inputs
  ☐ Recovers from errors
  ☐ Respects timeout limits
  ☐ Supports retry logic
  ☐ Produces expected output format

TESTABILITY (5 checks):
  ☐ Unit tests included (≥5)
  ☐ Integration tests included (≥3)
  ☐ Example inputs provided
  ☐ Expected outputs provided
  ☐ Failure cases documented
```

### Automated Quality Scoring

```
Quality Score = (completeness + clarity + safety + functionality + testability) / 5

Score Ranges:
  90-100: Production Ready (deploy immediately)
  80-89:  Good (one more review recommended)
  70-79:  Acceptable (improvements needed)
  60-69:  Draft (significant work needed)
  <60:    Incomplete (reject, start over)

Minimum for Production: 85/100
Recommended Target: 92/100
```

### Quality Assessment Example

```yaml
quality_assessment:
  skill_name: "research-paper-analyzer"
  version: "1.2.3"
  assessed_by: "quality-gate-v2"
  assessment_date: "2026-06-23T16:00:00Z"
  
  scores:
    completeness:
      score: 92/100
      checks_passed: 8/8
      comments: "All components present and well-defined"
    
    clarity:
      score: 88/100
      checks_passed: 5/5
      comments: "Clear, but 2 sections could use examples"
    
    safety:
      score: 95/100
      checks_passed: 7/7
      comments: "Excellent safety design"
    
    functionality:
      score: 89/100
      checks_passed: 5/6
      comments: "Timeout handling needs improvement"
    
    testability:
      score: 90/100
      checks_passed: 5/5
      comments: "Comprehensive test coverage"
  
  overall_score: 90.8/100
  status: "PRODUCTION_READY"
  recommendation: "✅ Approved for production"
  mandatory_improvements: []
  optional_improvements:
    - "Add example for edge case handling"
    - "Document timeout behavior"
```

---

## 6. COMPOSITION FRAMEWORK

### Skill Dependency Graph

```yaml
graph:
  nodes:
    - id: "search-papers"
      version: "1.2.0"
      depends_on: []
      
    - id: "extract-insights"
      version: "2.0.1"
      depends_on: ["search-papers"]
      
    - id: "generate-report"
      version: "1.0.0"
      depends_on: ["extract-insights"]
      
    - id: "validate-report"
      version: "1.1.0"
      depends_on: ["generate-report"]
  
  edges:
    - from: "search-papers"
      to: "extract-insights"
      data_flow: "papers"
      
    - from: "extract-insights"
      to: "generate-report"
      data_flow: "insights"
      
    - from: "generate-report"
      to: "validate-report"
      data_flow: "report"

composition:
  type: "sequential"
  order:
    1: "search-papers"
    2: "extract-insights"
    3: "generate-report"
    4: "validate-report"
```

### Composition Validation

```
Before executing composed skills:

1. ✓ Check dependencies are installed
2. ✓ Check versions are compatible
3. ✓ Check data flow matches (output of skill A matches input of skill B)
4. ✓ Check for circular dependencies
5. ✓ Check for version conflicts
6. ✓ Check for resource constraints
7. ✓ Check for security isolation
8. ✓ Dry-run with sample data

If any check fails:
  → Stop composition
  → Report specific error
  → Suggest remediation
```

---

## 7. ADVANCED SKILL TEMPLATES

### Template 1: Data Processing Skill

```yaml
name: "{{process_name}}"
version: "1.0.0-stable"
type: "data_processing"

# LAYER 1: ROLE
role: |
  You are a {{data_type}} processing specialist.
  Your expertise:
  - Data validation and cleaning
  - Pattern detection
  - Error recovery
  
# LAYER 2: TASK
primary_goal: "Transform raw {{data_type}} into clean, validated {{output_type}}"

inputs:
  - name: "raw_data"
    type: "{{data_format}}"
    schema: "{{json_schema}}"
    examples: ["example1", "example2"]

outputs:
  - name: "cleaned_data"
    type: "{{output_format}}"
    schema: "{{json_schema}}"
    examples: ["example1", "example2"]

success_metrics:
  - "Accuracy: ≥99% (validated against ground truth)"
  - "Coverage: ≥95% (handle edge cases)"
  - "Speed: <1s for 1000 records"

# LAYER 3: GUARDRAILS
never_items:
  - NEVER drop data without logging
  - NEVER modify timestamp values
  - NEVER expose sensitive data in logs
  - NEVER fail silently
  - NEVER exceed rate limits

# LAYER 4: EXAMPLES
examples:
  good:
    input: "{{example_input_1}}"
    output: "{{example_output_1}}"
    explanation: "Handles normal case correctly"
  
  edge_case:
    input: "{{example_input_2}}"
    output: "{{example_output_2}}"
    explanation: "Handles edge case with special characters"
  
  error_case:
    input: "{{example_input_3}}"
    output: "error: {{error_message}}"
    explanation: "Gracefully rejects invalid input"

# LAYER 5: ERROR HANDLING
error_recovery:
  - condition: "malformed_input"
    action: "return structured error"
    retry: true
    
  - condition: "data_validation_fails"
    action: "log details, continue with partial data"
    retry: false
    
  - condition: "timeout"
    action: "checkpoint and resume"
    retry: true

# COMPOSITION
compose_next: "downstream-skill"
data_flow: "cleaned_data"

# TESTING
unit_tests:
  - test: "valid_input"
    input: "{{test_input_1}}"
    expected: "{{test_output_1}}"
  
  - test: "invalid_input"
    input: "{{test_input_2}}"
    expected: "error"
```

### Template 2: Decision-Making Skill

```yaml
name: "{{decision_name}}"
version: "1.0.0-stable"
type: "decision_making"

role: |
  You are an expert decision-maker in {{domain}}.
  You make judgment calls based on evidence and best practices.

primary_goal: "Evaluate {{input_type}} and make sound {{decision_type}}"

decision_framework:
  phase_1: "Understand the situation"
    - Identify key factors
    - Gather relevant data
    - Clarify constraints
  
  phase_2: "Generate options"
    - Brainstorm alternatives
    - Evaluate feasibility
    - Estimate outcomes
  
  phase_3: "Make decision"
    - Compare options
    - Apply decision criteria
    - Document reasoning
  
  phase_4: "Communicate decision"
    - Explain rationale
    - Note risks
    - Suggest next steps

success_metrics:
  - "Decisions align with policy {{policy_version}}"
  - "Reasoning is documented"
  - "Confidence score ≥ 0.8"

never_items:
  - NEVER make decisions without evidence
  - NEVER ignore edge cases
  - NEVER fail to document reasoning
  - NEVER expose confidential info in decision
  - NEVER make irreversible decisions without approval

output_format:
  decision: "string (the actual decision)"
  confidence: "float (0.0-1.0)"
  reasoning: "string (why this decision)"
  alternatives_considered: "[list of alternatives]"
  risks: "[potential risks]"
  next_steps: "[recommended actions]"
```

### Template 3: Analytical Skill

```yaml
name: "{{analysis_name}}"
version: "1.0.0-stable"
type: "analytical"

role: |
  You are a data scientist and analyst specializing in {{domain}}.
  You provide deep, evidence-based insights.

analysis_methodology:
  - Data collection
  - Statistical testing
  - Pattern identification
  - Hypothesis validation
  - Insight synthesis

success_metrics:
  - "Statistical significance p < 0.05"
  - "Effect size ≥ {{threshold}}"
  - "Reproducible results"

never_items:
  - NEVER report correlation as causation
  - NEVER cherry-pick data
  - NEVER ignore confounding variables
  - NEVER overstate confidence
  - NEVER use p-hacking

output_format:
  findings: "string (what you found)"
  evidence: "list (supporting data/stats)"
  confidence_level: "high/medium/low"
  caveats: "list (limitations)"
  implications: "list (what this means)"
  recommendations: "list (suggested actions)"
```

---

## 8. META-SKILL GENERATOR

### Generating Skills from Specifications

```yaml
skill_generator_meta_skill:
  input: "Skill specification document"
  
  process:
    1. Parse spec document
    2. Validate completeness
    3. Generate SKILL.md structure
    4. Create system prompt layers
    5. Build tools and functions
    6. Generate test suite
    7. Create documentation
    8. Validate quality
    9. Package for deployment
  
  output: "Production-ready SKILL.md file"

example_generation:
  input_spec: |
    Name: "sentiment-analyzer"
    Domain: "NLP"
    Input: Text
    Output: Sentiment + confidence
    Success Metric: 90% accuracy on labeled data
  
  auto_generated_skill:
    role: "NLP sentiment analysis expert"
    primary_goal: "Analyze text sentiment with 90%+ accuracy"
    tools: ["text_preprocessor", "bert_model", "confidence_scorer"]
    never_items: 8 (auto-generated based on safety best practices)
    examples: 5 (generated from domain knowledge)
    tests: 10+ (auto-generated)
```

---

## 9. COMPOSITION & EXECUTION PATTERNS

### Serial Execution

```
INPUT → SKILL_A → SKILL_B → SKILL_C → OUTPUT

Each skill waits for previous to complete
Total time = Time(A) + Time(B) + Time(C)
```

### Parallel Execution

```
         → SKILL_A →
INPUT →   → SKILL_B → MERGE → OUTPUT
         → SKILL_C →

All skills run simultaneously
Total time = max(Time(A), Time(B), Time(C)) + Merge time
```

### Branching Execution

```
INPUT
  ↓
[ROUTER SKILL]
  ├→ If condition_A → SKILL_A
  ├→ If condition_B → SKILL_B
  └→ Else → SKILL_C
  ↓
RESULT
```

### Loop Execution

```
INPUT
  ↓
[SKILL] (iteration 1)
  ↓
[CHECK]: Continue? 
  ├→ Yes → [SKILL] (iteration 2)
  └→ No → OUTPUT
```

---

## 10. SKILL MARKETPLACE & VERSIONING

### Publishing Skills

```yaml
skill_manifest:
  name: "research-paper-analyzer"
  version: "1.2.3-stable"
  
  metadata:
    author: "AI Research Team"
    license: "MIT"
    documentation: "https://..."
    repository: "https://..."
    
  requirements:
    min_agent_os_architect: "1.1.0"
    dependencies:
      - "llm-base-skill@1.0.0"
      - "data-tools@2.1.0"
    
  capabilities:
    - "Extract paper metadata"
    - "Analyze methodology"
    - "Summarize findings"
    - "Generate citations"
    
  performance:
    throughput: "100 papers/minute"
    latency_p99: "850ms"
    cost: "$0.05 per paper"
    
  reliability:
    uptime: "99.9%"
    error_rate: "<0.1%"
    
  quality_score: 92/100
```

### Versioning Compatibility Matrix

```
Skill Version → 1.0.0 | 1.1.0 | 1.2.0 | 1.2.1 | 2.0.0
Agent OS Arch. v1.0 → ✓    | ✓    | ✓    | ✓    | ✗
Agent OS Arch. v1.1 → ✓    | ✓    | ✓    | ✓    | ✓
Agent OS Arch. v1.2 → ✓    | ✓    | ✓    | ✓    | ✓

Upgrade Path:
  1.0.0 → 1.1.0: Automatic (backward compatible)
  1.1.0 → 1.2.0: Automatic (backward compatible)
  1.2.0 → 1.2.1: Automatic (bug fix only)
  1.2.1 → 2.0.0: Manual (breaking changes)
```

---

## ADVANCED SKILL GENERATION CHECKLIST

When building a skill using this advanced system:

```
PREPARATION:
  ☐ Define skill purpose clearly
  ☐ Identify domain expertise required
  ☐ List success metrics
  ☐ Plan test cases

GENERATION:
  ☐ Choose appropriate template
  ☐ Fill in all layers (role, task, guardrails, examples, recovery)
  ☐ Design system prompt with Constitutional AI
  ☐ Create composition plan
  ☐ Version planning

VALIDATION:
  ☐ Run through 40-point quality checklist
  ☐ Achieve ≥85/100 quality score
  ☐ Test with sample data
  ☐ Validate all examples work

COMPOSITION:
  ☐ Map skill dependencies
  ☐ Plan execution order
  ☐ Define data flows
  ☐ Validate compatibility

VERSIONING:
  ☐ Set initial version (1.0.0-stable or -beta)
  ☐ Create version history template
  ☐ Plan evolution strategy
  ☐ Document backward compatibility

DEPLOYMENT:
  ☐ Create skill manifest
  ☐ Package for distribution
  ☐ Document dependencies
  ☐ Publish to marketplace

MONITORING:
  ☐ Track usage metrics
  ☐ Monitor quality scores
  ☐ Collect feedback
  ☐ Plan next version
```

---

**ADVANCED SKILL GENERATION = Composable + Versioned + Validated + Governed Skills**
