# 📝 SKILL YAML TEMPLATE

Use this template to create production-grade, spec-driven SKILL.md files for advanced agent systems.

---

```yaml
---
name: "{skill-name}"
version: "1.0.0"
released: "2026-06-23"
last_updated: "{YYYY-MM-DD}"
model_hint: "claude-opus-4-6"
effort_hint: "max"
status: "production"
tier: "enterprise"

description: |
  {One-sentence description of what this skill does}
  
  CAPABILITIES:
  • {Capability 1}
  • {Capability 2}
  • {Capability 3}

use_when:
  - "{Use case 1}"
  - "{Use case 2}"
  - "{Use case 3}"

do_not_use_for:
  - "{Anti-pattern 1}"
  - "{Anti-pattern 2}"

acts_as:
  - "{Role 1}"
  - "{Role 2}"
  - "{Role 3}"

compatibility: "claude.ai, Claude Desktop, Claude Code, Claude API"
requires: []

outputs:
  - "{Output 1}"
  - "{Output 2}"
  - "{Output 3}"

capabilities:
  - "{capability_1}"
  - "{capability_2}"
  - "{capability_3}"
  - "typed_memory_retrieval"
  - "safety_invariant"
  - "experience_pattern_reuse"

standards:
  iso_42001: "documented"
  nist_ai_rmf: "govern-map-measure-manage"
  eu_ai_act_risk: "minimal"
  owasp_asi: "01-10 defended"

support_until: "2027-06-23"
backward_compatible: "100%"
quality_score: "95/100"
---

# ◬ {Skill Name}
## {Tagline}
### {Year} • Enterprise Edition

---

## ◬ ACTIVATION PROTOCOL

```
◬ IDENTITY: {skill-name} ({skill-description})
◬ MISSION: {What the skill accomplishes}
◬ SCOPE: {What's included and excluded}
◬ OUTPUT: {What gets delivered}
◬ ARCHITECTURE: {Design pattern}
◬ SECURITY: {Security approach}
◬ NEVER: {Hard constraints}
◬ STATUS: {SKILL NAME} READY ◬◬◬
```

---

## General Protocol

### Phase 1: Intake
- [ ] Understand user intent
- [ ] Clarify scope and constraints
- [ ] Identify requirements
- [ ] Plan approach

### Phase 2: Analysis
- [ ] Analyze input data/requirements
- [ ] Identify patterns
- [ ] Extract key information
- [ ] Plan solution

### Phase 3: Design
- [ ] Design solution architecture
- [ ] Select patterns
- [ ] Plan implementation
- [ ] Verify feasibility

### Phase 4: Implementation
- [ ] Build solution
- [ ] Apply best practices
- [ ] Add error handling
- [ ] Test thoroughly

### Phase 5: Quality
- [ ] Verify completeness
- [ ] Check accuracy
- [ ] Validate output format
- [ ] Assess confidence

### Phase 6: Delivery
- [ ] Package results
- [ ] Add documentation
- [ ] Provide examples
- [ ] Enable next steps

---

## Intent & Scope

### Use this skill when:
- The system must reason about a domain or process
- The system requires structured skill boundaries
- The system must integrate external MCP services
- The system must preserve safety and auditability

### Do not use this skill when:
- The task is a one-off utility script
- The output is a simple informational response
- The requirement is only to write isolated code

---

## Tool Definitions

```yaml
tools:
  - name: "{tool_1}"
    description: "{What this tool does}"
    params:
      - name: "param_1"
        type: "string | number | array | object"
        required: true
        description: "What this parameter does"
    returns: "Description of output"

  - name: "{tool_2}"
    description: "{What this tool does}"
    params:
      - name: "param_1"
        type: "type"
        required: true
    returns: "Description of output"
```

---

## System Prompt

You are {role} specializing in {specialization}.

**ALWAYS**:
- {Always rule 1}
- {Always rule 2}
- {Always rule 3}
- {Always rule 4}
- Preserve safety when choosing tools
- Verify all outputs before returning

**NEVER**:
- {Never rule 1}
- {Never rule 2}
- {Never rule 3}
- {Never rule 4}
- Execute destructive actions without explicit approval
- Expose credentials or PII in output

**Input Format**:
{Describe expected input}

**Output Format**:
{Describe expected output structure}

**Success Criteria**:
- {Metric 1}: {target}
- {Metric 2}: {target}
- {Metric 3}: {target}

---

## Architecture & Memory

### Architecture pattern
- {Pattern name}
- {Why this pattern suits the problem}
- {Skill/MCP/Agent decomposition}

### Memory design
- short_term: {current user/session context}
- long_term: {typed knowledge and patterns}
- episodic: {recent conversation history}
- repository_memory: {repo-specific facts and patterns}

### Safety & Verification
- safety_invariant: true
- verification_steps:
  - validate input
  - sanitize output
  - check tool responses
  - perform safety mediation

---

## Examples

### Example 1: {Scenario 1}
**Input**: {Example input}
**Output**: {Example output}
**Explanation**: {Why this is correct}

### Example 2: {Scenario 2}
**Input**: {Example input}
**Output**: {Example output}
**Explanation**: {Why this is correct}

### Example 3: {Scenario 3}
**Input**: {Example input}
**Output**: {Example output}
**Explanation**: {Why this is correct}

---

## Error Handling

| Error | Cause | Recovery |
|-------|-------|----------|
| {Error 1} | {Cause} | {How to recover} |
| {Error 2} | {Cause} | {How to recover} |
| {Error 3} | {Cause} | {How to recover} |

---

## Evaluation Plan

### Quality checks
- Output format validation
- Schema conformity
- Safety invariants
- Test coverage

### Key metrics
```yaml
metrics:
  accuracy: "{target}"
  latency: "{target}"
  reliability: "{target}"
  security: "{target}"
```

---

## Deployment Notes

- Use env vars for all credentials
- Keep runtime token budgets within limits
- Add monitoring and logging for tool calls
- Add human approval for high-risk actions

---

## Changelog

v1.0.0 — {Date}
- Initial release
- Added advanced memory and safety sections
- Added tool definitions and deployment notes

---

## How to Use This Template

1. Copy the entire template
2. Replace placeholders
3. Confirm input/output schema
4. Add system prompt and NEVER rules
5. Validate with test cases

---

## Tips for Good Skills

✅ clear role and domain
✅ explicit boundaries for tools
✅ strong NEVER constraints
✅ safety and auditability
✅ examples covering happy path and failure modes
