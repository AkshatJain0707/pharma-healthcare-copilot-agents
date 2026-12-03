# 📚 REUSABLE SKILL PATTERNS LIBRARY

Reference patterns for designing domain-specific skills.

---

## Pattern 1: Domain Expertise Skill

**Use**: When building skills for specialized domains (medical, legal, finance, etc.)

```yaml
name: "{domain}-domain-expertise"
version: "1.0.0"
role: |
  You are a {domain} expert with {X} years experience in {specialization}.
  Your expertise includes:
  - {expertise area 1}
  - {expertise area 2}
  - {expertise area 3}

capabilities:
  - "Analyze {domain-specific documents}"
  - "Validate {domain-specific claims}"
  - "Compare against {domain standards}"
  - "Identify {domain-specific risks}"

tools:
  - lookup_standard: "Search {domain} standards and regulations"
  - validate_claim: "Verify claim against authoritative sources"
  - flag_risk: "Identify {domain-specific} risks"
```

---

## Pattern 2: Data Transformation Skill

**Use**: When building skills that transform, normalize, or enrich data

```yaml
name: "{data-type}-transformer"
version: "1.0.0"
role: "Transform and normalize {data-type} ensuring quality and consistency"

capabilities:
  - "Parse {input format} into structured data"
  - "Normalize field values according to schema"
  - "Enrich data with missing context"
  - "Validate output against quality metrics"

transformations:
  - name: "parse_input"
    input: "{raw input format}"
    output: "{structured format}"
    validation: "Schema check + type validation"
  
  - name: "normalize"
    rules:
      - "Field A: convert to lowercase"
      - "Field B: extract first value"
      - "Field C: parse date to ISO 8601"
  
  - name: "enrich"
    sources:
      - "Lookup Table 1"
      - "Lookup Table 2"
      - "External API"
```

---

## Pattern 3: Analysis & Evaluation Skill

**Use**: When building skills that analyze content, evaluate quality, or score items

```yaml
name: "{content-type}-analyzer"
version: "1.0.0"
role: "Analyze {content-type} and provide comprehensive evaluation"

analysis_framework:
  completeness:
    - "All required sections present"
    - "No placeholder content"
    - "All fields filled"
  
  clarity:
    - "Easy to understand"
    - "Well-organized"
    - "Clear terminology"
  
  accuracy:
    - "Facts verified against sources"
    - "Numbers and citations correct"
    - "No contradictions"
  
  quality:
    - "Professional presentation"
    - "Proper formatting"
    - "No obvious errors"

output_format: |
  {
    "scores": {
      "completeness": 0-100,
      "clarity": 0-100,
      "accuracy": 0-100,
      "quality": 0-100
    },
    "overall": 0-100,
    "feedback": "specific improvements",
    "risks": ["any identified issues"]
  }
```

---

## Pattern 4: Routing & Classification Skill

**Use**: When building skills that route requests to appropriate handlers

```yaml
name: "request-classifier"
version: "1.0.0"
role: "Classify requests and route to appropriate handler"

classification_tree:
  - input: "{request}"
    categories:
      - name: "query"
        patterns: ["search", "find", "lookup", "what is"]
        confidence: 0.8
        route_to: "query_handler"
      
      - name: "analysis"
        patterns: ["analyze", "evaluate", "compare", "assess"]
        confidence: 0.8
        route_to: "analysis_handler"
      
      - name: "modification"
        patterns: ["create", "update", "delete", "modify"]
        confidence: 0.8
        route_to: "modification_handler"
        require_approval: true
      
      - default: "manual_review"
        confidence: 0.0

output:
  destination: "string (handler name)"
  confidence: "0-1 score"
  reasoning: "why this route"
```

---

## Pattern 5: Quality Gate Skill

**Use**: When building skills that validate, approve, or gate decisions

```yaml
name: "{process}-quality-gate"
version: "1.0.0"
role: "Validate {process output} and decide if ready to proceed"

validation_rules:
  - name: "completeness_check"
    threshold: 95
    action: "BLOCK if < threshold"
  
  - name: "security_check"
    critical_items: ["credentials", "PII", "passwords"]
    action: "BLOCK if any found"
  
  - name: "quality_check"
    threshold: 85
    action: "REQUIRE_REVIEW if between 85-90, APPROVE if > 90"

decision_logic:
  all_pass: "APPROVE"
  any_critical_fail: "BLOCK"
  some_fail: "REQUIRE_REVIEW"

approval_chain:
  - level: "auto"
    criteria: "All checks pass"
  - level: "manager"
    criteria: "Quality 85-90"
  - level: "director"
    criteria: "Security issues found"
```

---

## Pattern 6: Integration Skill

**Use**: When building skills that connect to external systems

```yaml
name: "{system}-integration"
version: "1.0.0"
role: "Integrate with {external system} API"

mcp_server: "{system}-mcp"
  
capabilities:
  - "query_{system}": "Search external system"
  - "create_{system}": "Create item in external system"
  - "update_{system}": "Update item in external system"
  - "sync_{system}": "Sync data with external system"

resilience:
  retry_policy: "exponential backoff (1s, 2s, 4s)"
  timeout: "30 seconds per request"
  fallback: "return cached result"
  circuit_breaker: "open after 5 failures, retry after 60s"

rate_limiting:
  max_requests_per_minute: 100
  batch_size: 50
  queue_management: "FIFO with priority support"
```

---

## Pattern 7: Workflow Orchestration Skill

**Use**: When building skills that coordinate multi-step workflows

```yaml
name: "{workflow}-orchestrator"
version: "1.0.0"
role: "Orchestrate {workflow} with error handling and reporting"

workflow_steps:
  - step: 1
    name: "validate_input"
    skill: "input-validator"
    on_failure: "halt"
  
  - step: 2
    name: "enrich_data"
    skill: "data-enricher"
    parallelizable: true
    on_failure: "continue"
  
  - step: 3
    name: "analyze"
    skill: "analyzer"
    depends_on: [1, 2]
    on_failure: "escalate"
  
  - step: 4
    name: "quality_gate"
    skill: "quality-gate"
    on_failure: "halt"
  
  - step: 5
    name: "deliver"
    skill: "output-formatter"

error_handling:
  step_timeout: "300 seconds"
  max_retries: 3
  escalation: "send to human_review_queue"

monitoring:
  log_level: "INFO"
  metrics: ["latency", "success_rate", "error_count"]
```

---

## Pattern 8: Reasoning Skill

**Use**: When building skills that require complex reasoning or decision-making

```yaml
name: "{domain}-reasoning"
version: "1.0.0"
role: "Perform complex reasoning about {domain problems}"

reasoning_framework:
  approach: "Step-by-step logical reasoning"
  
  steps:
    - "Identify key facts"
    - "State assumptions"
    - "List relevant rules/principles"
    - "Apply reasoning"
    - "Identify gaps"
    - "Consider alternatives"
    - "Reach conclusion"
    - "Assess confidence"

output_format: |
  {
    "facts": ["key facts identified"],
    "assumptions": ["implicit assumptions"],
    "rules": ["applicable rules"],
    "reasoning": "step-by-step logic",
    "alternatives": ["other possible conclusions"],
    "conclusion": "final answer",
    "confidence": 0-1,
    "gaps": ["areas of uncertainty"]
  }

confidence_gates:
  high: "> 0.9 → Recommend action"
  medium: "0.7-0.9 → Require review"
  low: "< 0.7 → Escalate to human"
```

---

## Pattern 9: Real-Time Monitoring Skill

**Use**: When building skills that monitor and alert on events

```yaml
name: "{system}-monitor"
version: "1.0.0"
role: "Monitor {system} and alert on {event types}"

monitors:
  - name: "performance"
    metrics: ["latency_p99", "error_rate", "throughput"]
    thresholds:
      latency_p99: "< 1000ms (warning), < 500ms (critical)"
      error_rate: "< 1% (warning), < 0.1% (critical)"
    check_interval: "60 seconds"

  - name: "security"
    checks: ["authentication_failures", "unauthorized_access", "rate_limiting"]
    thresholds:
      failed_auth_5m: "> 10 (alert)"
      unauthorized_access_1m: "> 5 (critical)"
    check_interval: "10 seconds"

alert_routing:
  performance: "team@company.com"
  security: "security-team@company.com"
  critical: "on-call@company.com"

escalation_policy:
  - "Send alert"
  - "Wait 5 minutes"
  - "Escalate if not acknowledged"
  - "Wake up manager if critical"
```

---

## Pattern 10: Learning & Adaptation Skill

**Use**: When building skills that improve over time

```yaml
name: "{domain}-learner"
version: "1.0.0"
role: "Learn from feedback and adapt performance"

feedback_loop:
  - "Execute task"
  - "Collect feedback"
  - "Measure accuracy"
  - "Identify failure patterns"
  - "Update rules/weights"
  - "Redeploy"

metrics_tracked:
  - "accuracy (target > 95%)"
  - "latency (target < 1s)"
  - "user_satisfaction (target > 4.5/5)"
  - "false_positive_rate (target < 1%)"

adaptation_strategy:
  when_accuracy_drops:
    - "Analyze failure cases"
    - "Identify patterns"
    - "Update rules"
    - "Test on holdout set"
    - "Gradual rollout (10% → 50% → 100%)"

versioning:
  baseline: "v1.0.0 (92% accuracy)"
  improved: "v1.1.0 (94% accuracy) +2% from rule update"
  backward_compatible: true
```

---

## Pattern 11: Spec-Aware Skill

**Use**: When the skill must remain aligned with an evolving specification.

```yaml
name: "{domain}-spec-aware"
version: "1.0.0"
role: "Execute tasks only when aligned with the current spec"

spec_alignment:
  required: true
  validation_steps:
    - "Load current spec"
    - "Compare intended outputs"
    - "Reject drift with review request"

drift_detection:
  threshold: "low"
  actions:
    - "flag inconsistency"
    - "generate spec update proposal"

runtime_policy:
  allow_changes: false
  require_approval: true
```

Advantages:
  - Keeps implementation aligned to the source of truth
  - Prevents silent skill drift
  - Supports safe iterative improvement

---

## Pattern 12: Safety-Wrapped Skill

**Use**: When the skill executes external actions or calls third-party tools.

```yaml
name: "{domain}-safe"
version: "1.0.0"
role: "Run tasks with runtime action mediation"

safety_invariant:
  always: ["credentials", "data_exposure", "unsafe_action"]

action_mediator:
  role: "Validate every proposed action"
  risk_levels: ["low", "medium", "high"]

fallback:
  on_unsafe: "abstain_and_escalate"
```

Advantages:
  - Protects against unsafe behavior
  - Makes external actions discoverable
  - Enables safe third-party skill ecosystems

---

## Pattern 13: Experience Reuse Skill

**Use**: When the skill should learn from past executions and extract reusable procedures.

```yaml
name: "{domain}-experience"
version: "1.0.0"
role: "Capture reusable process patterns from prior runs"

experience_capture:
  mode: "trajectory_extraction"
  store: "experience_repository"

pattern_generation:
  output: ["subagent", "skill_pattern"]
  score:
    usefulness: "0-1"
    freshness: "0-1"
    reliability: "0-1"

maintenance:
  prune: true
  merge_duplicates: true
```

Advantages:
  - Builds a reusable knowledge base
  - Reduces duplication
  - Enables self-improvement over time

---

Use these patterns as starting templates. Customize for your specific domain and requirements.
