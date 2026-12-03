# Assets and References Guide

This guide explains how to use the `assets/` templates and `references/` pattern libraries to build advanced `agent-os-architect` systems.

## Assets

### Templates
- `assets/skill_template.md` — Use when generating or refining skill specifications.
- `assets/architecture_template.md` — Use when designing system topology, agent roles, and data flows.
- `assets/evaluation_template.md` — Use to define tests and validation requirements.
- `assets/mcp_template.md` — Use when defining external integration services and tool contracts.
- `assets/prd_template.md` — Use when translating an idea into a product requirement document.
- `assets/startup_template.md` — Use when building startup strategy and go-to-market plans.
- `assets/deployment_template.md` — Use when designing deployment, monitoring, and operations.

## References

### Pattern Libraries
- `references/AGENT_ORCHESTRATION_PATTERNS.md` — Choose the right orchestration pattern for complex agent flows.
- `references/AGENT_PATTERNS.md` — Select the correct agent topology and role pattern.
- `references/SKILL_PATTERNS.md` — Use for skill-level architecture, safety, and adaptation patterns.
- `references/MCP_PATTERNS.md` — Use for external service and integration patterns.
- `references/EVALUATION_PATTERNS.md` — Use for evaluation design and regression strategy.
- `references/DEPLOYMENT_PATTERNS.md` — Use for production release, scaling, and rollback patterns.
- `references/INTEROPERABILITY_PATTERNS.md` — Use for agent collaboration, MCP gateways, and contract-based integration.
- `references/STARTUP_PATTERNS.md` — Use for commercialization, growth, and product-market fit patterns.
- `references/2026_AGENT_RESEARCH_PATTERNS.md` — Use for the newest 2026 agent engineering research patterns.

## Workflow

1. Start with `SKILL.md` as the control plane for the system.
2. Use `assets/skill_template.md` and `assets/architecture_template.md` to capture system design.
3. Reference the `references/` files to choose appropriate patterns for agents, MCPs, evaluation, deployment, and interoperability.
4. Generate the first draft of the skill using `skills/` templates.
5. Validate using `scripts/skill-validator.py` and revise according to reference patterns.
6. For multi-skill systems, compose and merge with `scripts/skill-composer.py`.

## Best Practices

- Keep the specification as the source of truth.
- Use explicit ALWAYS/NEVER rules in prompts.
- Treat safety and evaluation as first-class design decisions.
- Use typed memory and repository-aware knowledge when available.
- Prefer stage-based MCP orchestration for serverless deployments.
