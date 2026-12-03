# System Specification Templates

## Template 1: System Architecture Document

```markdown
# [SYSTEM_NAME] — System Architecture Document

## Executive Summary

One paragraph overview of the system, what it does, who uses it, why it matters.

## System Classification

- **Type**: [Single-Agent / Multi-Agent / MCP Server / Hybrid]
- **Architecture Pattern**: [Coordinator / Swarm / Chain / Hierarchical / Custom]
- **Complexity**: [Simple / Moderate / Complex]
- **Estimated Deployment**: [Date]

## High-Level Architecture

```
[ASCII diagram showing component flow]
```

## Component Definitions

### Component 1: [Name]
- **Type**: [Agent / MCP / Skill]
- **Purpose**: [One-sentence description]
- **Inputs**: [What data does it receive?]
- **Outputs**: [What data does it produce?]
- **Dependencies**: [What other components does it depend on?]

### Component 2: [Name]
[Repeat for each component]

## Data Flows

### Flow 1: [Trigger Scenario]
```
1. User provides input: [example]
2. Component A processes: [what happens]
3. Component B receives: [what is passed]
4. Component C outputs: [final result]
```

### Flow 2: [Error Scenario]
```
1. Error occurs: [what failure?]
2. Recovery path: [what happens?]
3. Fallback: [alternative if recovery fails]
```

## Integration Points

- **External APIs**: [List with rate limits]
- **Databases**: [Which databases, what operations]
- **Message Queues**: [If any]
- **Human Interfaces**: [Where do humans interact?]

## Success Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Accuracy | ≥95% | TBD |
| Latency | <10s | TBD |
| Availability | ≥99% | TBD |
| Throughput | 100 req/min | TBD |

## Non-Functional Requirements

- **Security**: [Compliance, auth, encryption]
- **Scalability**: [Max concurrent users/requests]
- **Reliability**: [Uptime, recovery]
- **Maintainability**: [How is it updated?]

## Deployment Strategy

- **Environment**: [Production / Staging / Development]
- **Hosting**: [Cloud provider / On-premise]
- **Monitoring**: [What is monitored?]
- **Alerting**: [What triggers alerts?]

---
```

## Template 2: Agent Specification

```yaml
# [AGENT_NAME] Agent Specification

version: 1.0.0
created: [DATE]
last_updated: [DATE]

## Identity

name: "[Agent Name]"
role: "[One sentence describing the agent's primary responsibility]"
domain: "[Domain of expertise]"

## System Prompt

**ROLE**: [Clear role statement]

**RESPONSIBILITY**: [What this agent is responsible for]

**CONSTRAINTS**:
- ALWAYS: [Desired behavior 1]
- ALWAYS: [Desired behavior 2]
- NEVER: [Forbidden behavior 1]
- NEVER: [Forbidden behavior 2]

[Full system prompt text...]

## Tools & Capabilities

### Tool 1: [Name]
- **Description**: [What does this tool do?]
- **Parameters**:
  - `param1` (string, required): [Description]
  - `param2` (integer, optional): [Description]
- **Returns**: [Output structure]
- **Error Cases**: [What can go wrong?]

### Tool 2: [Name]
[Repeat for each tool]

## Success Criteria

- **Accuracy**: ≥95% accuracy on test cases
- **Completion**: Finishes within 30s for typical request
- **Clarity**: Explanations are clear and justified
- **Safety**: Respects all guardrails

## Error Handling

| Error Type | Symptom | Recovery |
|-----------|---------|----------|
| API Timeout | No response after 30s | Retry with backoff |
| Invalid Input | Parameters don't match schema | Return formatted error to user |
| Unknown Error | Unexpected exception | Log and alert human |

## Integration Requirements

- **Depends On**: [List of MCPs/Skills this agent uses]
- **Used By**: [List of other agents that call this agent]
- **Communication Protocol**: [REST/gRPC/Message Queue/Direct]

---
```

## Template 3: MCP Specification

```yaml
# [MCP_NAME] — MCP Server Specification

version: 1.0.0
created: [DATE]

## Service Metadata

name: "[MCP Name]"
description: "[One sentence description]"
version: "[Version]"
maintainer: "[Team/Person]"

## Authentication

```yaml
type: "[OAUTH2 / API_KEY / BEARER_TOKEN / CUSTOM]"
env_variable: "[ENV_VAR_NAME]"
setup_documentation: "[URL or inline instructions]"
scopes:
  - "[scope1]"
  - "[scope2]"
expiration:
  type: "[none / absolute_expiry / token_expiry]"
  ttl_seconds: 3600
```

## Rate Limiting

```yaml
requests_per_second: 10
requests_per_day: 10000
max_concurrent_requests: 5
burst_allowed: true
burst_size: 20

backoff_strategy: "exponential"
backoff_multiplier: 2
backoff_max_wait: 300  # 5 minutes

retry_policy:
  max_attempts: 3
  retry_on: [429, 503, 504]  # Rate limit, Service Unavailable, Gateway Timeout
```

## Tools

### Tool 1: [Name]

```yaml
name: "[Tool name]"
description: "[What this tool does]"
parameters:
  type: "object"
  required: ["param1"]
  properties:
    param1:
      type: "string"
      description: "[Parameter description]"
      example: "[Example value]"
    param2:
      type: "integer"
      description: "[Parameter description]"
      minimum: 1
      maximum: 100
      default: 10

returns:
  type: "object"
  properties:
    success:
      type: "boolean"
    data:
      type: "array"
      items:
        - id: "string"
        - name: "string"
    error:
      type: "string"
      
error_responses:
  - status: 400
    code: "INVALID_PARAMETER"
    message: "[Error message]"
  - status: 429
    code: "RATE_LIMIT"
    message: "Rate limited, retry after X seconds"
  - status: 503
    code: "SERVICE_UNAVAILABLE"
    message: "External service temporarily unavailable"
```

### Tool 2: [Name]
[Repeat for each tool]

## Data Models

### Input Model: [Name]
```json
{
  "query": "string",
  "filters": {
    "year_from": "integer",
    "year_to": "integer"
  },
  "options": {
    "limit": "integer",
    "offset": "integer"
  }
}
```

### Output Model: [Name]
```json
{
  "success": "boolean",
  "data": [
    {
      "id": "string",
      "name": "string",
      "created_at": "timestamp"
    }
  ],
  "metadata": {
    "total_count": "integer",
    "page": "integer"
  }
}
```

## Error Handling

| HTTP Status | Code | Meaning | Recovery |
|------------|------|---------|----------|
| 400 | BAD_REQUEST | Invalid parameters | Fix request and retry |
| 401 | UNAUTHORIZED | Invalid credentials | Check API key |
| 429 | RATE_LIMITED | Too many requests | Wait and retry with backoff |
| 500 | SERVER_ERROR | Internal error | Retry with backoff |
| 503 | SERVICE_UNAVAILABLE | Service down | Try fallback MCP |

## Security & Compliance

- **Data Encryption**: [TLS 1.3 or higher]
- **Credential Storage**: [How credentials are stored]
- **Audit Logging**: [What is logged]
- **Compliance**: [HIPAA / GDPR / SOC2 / etc.]

## Monitoring & Alerting

```yaml
metrics:
  - name: "request_latency"
    threshold: "p95 < 1000ms"
  - name: "error_rate"
    threshold: "< 0.1%"
  - name: "availability"
    threshold: "> 99.9%"

alerts:
  - condition: "error_rate > 1%"
    severity: "high"
    action: "page oncall"
  - condition: "latency p95 > 5000ms"
    severity: "medium"
    action: "notify team"
```

---
```

## Template 4: Skill Specification

```yaml
# [SKILL_NAME] — Skill Specification

version: 1.0.0
domain: "[Domain of expertise]"

## Purpose

[Clear one-sentence statement of what this skill enables]

## Trigger Examples

### Positive Triggers (agent SHOULD activate)
- "[User says this]"
- "[User does this]"
- "[User asks for this]"

### Negative Triggers (agent should NOT activate)
- "[Looks like trigger but isn't]"
- "[Related topic but different task]"
- "[General question without specific request]"

## Expertise Layers

### Layer 1: Authority (Domain Knowledge)

[System prompt authority injection — core domain expertise, mental models, frameworks]

### Layer 2: Dispatch (Routing & Patterns)

[How to route different types of requests]

| Request Type | Handler | Pattern |
|--------------|---------|---------|
| Type A | Use approach X | [details] |
| Type B | Use approach Y | [details] |

### Layer 3: Scripts (Executable Logic)

[Data transformations, validations, calculations that can't be done in-prompt]

- `script1.py`: [What it does]
- `script2.py`: [What it does]

## Composition Rules

**Use this skill when:**
- [Condition 1]
- [Condition 2]
- [Condition 3]

**Do NOT use when:**
- [Antipattern 1]
- [Antipattern 2]

**Combines well with:**
- [Related skill 1]
- [Related skill 2]

## Success Criteria

- **Accuracy**: ≥95% on benchmark
- **Relevance**: Output stays in domain
- **Completeness**: Addresses all aspects of request
- **Clarity**: Reasoning is understandable

---
```

## Template 5: Requirements Specification (Gherkin)

```gherkin
Feature: [Feature name]
  Description: [What capability does this feature enable?]
  
  Background:
    Given the system is running
    And user is authenticated
    And [any other prerequisites]
  
  Scenario: [Scenario 1 name]
    Given [initial state]
    When user performs [action]
    Then [expected outcome]
    And [additional verification]
  
  Scenario: [Scenario 2 name]
    Given [initial state]
    When [action happens]
    Then [expected outcome]
    But [alternate outcome possibility]
  
  Scenario: [Error scenario]
    Given [initial state]
    When [failure condition occurs]
    Then [error is handled gracefully]
    And [recovery path is triggered]
```

---

**End Specification Templates**
