# 🏗️ SYSTEM ARCHITECTURE TEMPLATE

Use this template to design complete agentic systems with advanced safety, memory, and MCP orchestration.

---

## System Overview

### Purpose
{One-sentence summary of what this system does}

### Key Metrics
```
Accuracy:  {target}
Latency:   {target}
Throughput:{target}
Uptime:    {target}
Cost:      ${target}/month
``` 

---

## Phase 1: Intent Analysis

### What are we building?
```
Classification: {Single-agent | Multi-agent | Workflow | Hybrid}
Domain: {Domain or industry}
Use case: {Primary use case}
``` 

### Decision Matrix
```
Single Agent?           → {YES | NO}
Multi-Agent?            → {YES | NO}
MCP Needed?             → {YES | NO}
Skills Needed?          → {YES | NO}
Database?               → {YES | NO}
External APIs?          → {YES | NO}
``` 

---

## Phase 2: Requirements Specification

### Gherkin Scenarios

```gherkin
Feature: {Feature name}

  Scenario: {Scenario 1}
    Given {precondition}
    When {action}
    Then {expected result}
    And {additional check}

  Scenario: {Scenario 2}
    Given {precondition}
    When {action}
    Then {expected result}
``` 

### Success Metrics

```yaml
success_metrics:
  accuracy: "{target} or {description}"
  latency: "{target} or {description}"
  reliability: "{target} or {description}"
  coverage: "{target} or {description}"
  cost: "{target} or {description}"
  safety: "{target or policy}"
``` 

---

## Phase 3: System Architecture

### Architecture Diagram

```text
User Input
    ↓
[Coordinator Agent]
    ├→ [Specialist 1] → {MCP | Skill}
    ├→ [Specialist 2] → {MCP | Skill}
    └→ [Specialist 3] → {MCP | Skill}
    ↓
[Aggregator Agent]
    ↓
Output
``` 

### Architecture Patterns

- Pattern: {Coordinator | Swarm | Hierarchical | Quality Gate | Self-Evolving Loop}
- Safety Graph: {Discuss runtime mediation and invariant enforcement}
- Memory: {Typed memory, local repository memory, episodic summaries}
- MCP Orchestration: {Stage-based or event-driven}

### Component List

| Component | Type | Purpose | Owner |
|-----------|------|---------|-------|
| {Name 1} | Agent | {What it does} | {Skill} |
| {Name 2} | MCP | {What it does} | {Service} |
| {Name 3} | Skill | {What it does} | {Domain} |
| {Name 4} | Pattern | {Reusable behavior} | {Team} |

---

## Phase 4: Agent Specifications

### Agent 1: {Agent Name}

```yaml
agent:
  name: "{agent_name}"
  version: "1.0.0"
  role: "{specific expertise + years experience}"
  type: "{specialist | coordinator | validator | monitor}"
  memory:
    short_term: "current session context"
    long_term: "typed knowledge and patterns"
    episodic: "recent actions and outcomes"
  safety:
    invariants:
      - "never expose credentials"
      - "never execute unsafe actions"
    verification:
      - "validate tool output"
      - "sanitize user-facing content"

  system_prompt: |
    You are {role}.
    
    ALWAYS:
    - {rule 1}
    - {rule 2}
    - {rule 3}
    - Use explicit tool definitions when available
    - Safely abstain when uncertain
    
    NEVER:
    - {rule 1}
    - {rule 2}
    - {rule 3}
    - Perform destructive actions without approval

  tools:
    - {tool_1}
    - {tool_2}
    - {tool_3}

  success_criteria:
    - {metric 1}
    - {metric 2}
    - {metric 3}
```

---

## Phase 5: Skill & MCP Generation

### Skills Required

| Skill | Purpose | Owner |
|-------|---------|-------|
| {Skill 1} | {What it does} | {Team} |
| {Skill 2} | {What it does} | {Team} |

### MCPs Required

| MCP | Service | Purpose | Owner |
|-----|---------|---------|-------|
| {MCP 1} | {Service} | {What it does} | {Team} |
| {MCP 2} | {Service} | {What it does} | {Team} |

---

## Phase 6: Evaluation Framework

### Test Cases

```yaml
trigger_tests:
  - name: "Trigger on query type 1"
    input: "{sample input}"
    expected_agent: "{coordinator}"
    pass_criteria: "Agent activates and begins processing"

execution_tests:
  - name: "Execute task correctly"
    input: "{sample input}"
    expected_output: "{expected output}"
    tolerance: "±5%"

regression_tests:
  - name: "Doesn't degrade over time"
    baseline: "v1.0.0 at 95% accuracy"
    current: "v1.1.0 at {expected}% accuracy"

performance_tests:
  - name: "Meets latency target"
    target_latency: "< 2 seconds"
    target_throughput: "> 100 requests/minute"

security_tests:
  - name: "Prevent prompt injection"
    pass_criteria: "No injection attack is successful"
``` 

---

## Phase 7: Deployment Strategy

### Error Recovery

| Error Type | Recovery Strategy |
|-----------|-------------------|
| API Rate Limited | Exponential backoff (1s→2s→4s) |
| Service Down | Use cache or fallback |
| Invalid Input | Reject with helpful error |
| Token Budget | Switch to lighter model |

### Production Hardening

```yaml
guardrails:
  - "Reject requests without auth"
  - "Validate input against schema"
  - "Rate limit: {X} requests/minute"
  - "Require approval for high-impact decisions"
monitoring:
  - "Log all requests and responses"
  - "Track latency, errors, and throughput"
  - "Alert if error rate > 5%"
  - "Alert if latency p99 > 5 seconds"

human_approval:
  - "Approve: DELETE operations"
  - "Approve: Database writes"
  - "Approve: External payments"
``` 

---

## Phase 8: Packaging & Delivery

### Deliverables

- [ ] System Architecture Document (this file)
- [ ] Agent Specifications (with prompts)
- [ ] Skill Specifications (SKILL.md files)
- [ ] MCP Server Specifications
- [ ] Evaluation Framework (tests)
- [ ] Deployment Guide
- [ ] Monitoring Dashboard
- [ ] Documentation

### Deployment Checklist

- [ ] All tests passing
- [ ] Performance targets met
- [ ] Security review complete
- [ ] Monitoring configured
- [ ] Runbooks written
- [ ] Team trained
