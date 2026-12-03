# Deep Research Survey: 2026 Agent Patterns for Agent OS Architect

## Purpose
This document captures deep research into the latest agent architecture patterns, skill patterns, and agentic system patterns from 2026 research sources. It is the first step toward upgrading `agent-os-architect` to the next advanced level.

## Research Mandate
- Perform web research before building any upgrade.
- Anchor upgrades to published patterns, reproducible frameworks, and recent empirical evidence.
- Prioritize evidence from 2025-2026 agent systems, model-driven engineering, and production-grade safety research.
- Preserve the current `agent-os-architect` philosophy while adding new, validated meta-agent and skill patterns.

## Research Sources
1. arXiv papers via direct paper access and summaries
   - `2606.27045` The Spec Growth Engine
   - `2606.26859` AgentX: Self-Iteration for Recommender Systems
   - `2606.27251` OmniAct: Omnimodal Embodied Agents
   - `2603.28807` SafeClaw-R: Safe MAS Personal Assistants
   - `2605.18284` CommitDistill: Typed Memory for Software Repositories
   - `2601.22758` AutoRefine: Trajectory-to-Expertise Pattern Extraction
   - `2509.07595` AgentX: FaaS-hosted MCP Workflow Patterns
2. Trending agent engineering findings from Hugging Face and industry summaries
   - Agent context files as first-class persistent instructions
   - Non-functional requirements and security guardrails are under-specified in practice

## Key Emerging 2026 Patterns

### 1. Spec Growth Engine Pattern
- Problem: spec-code drift and context explosion in AI-assisted software development.
- Solution: machine-readable spec graph + Spine context assembler + vertical-slice growth protocol + drift gate.
- Upgrade signal: make skill generation and MCP design spec-aware, enforce spec-code coupling, and block divergent revisions.

### 2. Self-Evolving Agent Loop Pattern
- Papers: AgentX (recommender self-iteration), AgentX (FaaS MCP workflow).
- Components:
  - Brainstorm Agent: evidence synthesis and proposal ranking.
  - Developing Agent: repository-grounded code production with verification.
  - Evaluation Agent: safe rollout, guardrails, structured knowledge capture.
  - Harness Evolution layer: semantic-gradient self-improvement.
- Upgrade signal: embed closed-loop self-iteration into agent OS architecture and skill lifecycle.

### 3. Hierarchical Asynchronous Cyber-Physical Pattern
- Paper: OmniAct.
- Components:
  - Multimodal semantic planner across unified cyber-physical action spaces.
  - Adaptive hierarchical memory with event-boundary compression.
  - Asynchronous visual preemption engine for execution verification.
- Upgrade signal: incorporate hierarchical planning and separate planning/memory/verification in agent orchestration.

### 4. Safety-First Skill Mediation Pattern
- Papers: SafeClaw-R, SkillTrojan.
- Components:
  - Execution graph invariants enforced at runtime.
  - Safe skill wrappers and mediated action execution.
  - Third-party skill risk detection and containment.
- Upgrade signal: add explicit safety invariants to skill files and runtime guardrails for MPC/skill ecosystems.

### 5. Typed Knowledge Memory Pattern
- Paper: CommitDistill.
- Components:
  - Extract facts, skills, patterns from repository history.
  - Store as typed knowledge units rather than raw text.
  - Use budget-aware retrieval with abstention thresholds.
- Upgrade signal: strengthen agent memory with repository-anchored skill/pattern memory and trust-instrumented retrieval.

### 6. Experience Pattern Extraction Pattern
- Paper: AutoRefine.
- Components:
  - Extract dual-form experience patterns from agent trajectories.
  - Produce subagents for procedural subtasks and static skill patterns for guidelines.
  - Continuous scoring, pruning, merge maintenance.
- Upgrade signal: support automatic skill pattern extraction and repository maintenance to prevent pattern degradation.

### 7. Hybrid Resource-Aware Multi-Agent Pattern
- Related evidence: HASHIRU, AgentX.
- Components:
  - Hierarchical agent manager with dynamic hiring/firing.
  - Cost-aware model selection (local vs remote API).
  - Autonomous tool creation and budget management.
- Upgrade signal: add resource-aware hybrid intelligence and dynamic team management to agent OS.

### 8. MCP Deployment Pattern for FaaS and Scale
- Paper: AgentX (FaaS-hosted MCP services).
- Components:
  - Stage designer + planner + executor pattern.
  - MCP tool orchestration with cloud function deployment.
  - Cost / latency comparison of FaaS vs local MCP.
- Upgrade signal: expand `agent-os-architect` MCP guidance with FaaS-hosted MCP deployment patterns and stage-based orchestration.

### 9. Non-Functional Agent Context Pattern
- Source: Hugging Face agent context large-scale study.
- Insight: agent READMEs focus on functional context; security and performance are often missing.
- Upgrade signal: require explicit NFR sections in skill context and agent manifests.

### 10. Verification-Aware Architecture Evolution Pattern
- Papers: NOVA, SafeClaw-R.
- Components:
  - Verification cascade for architecture modifications.
  - Level-aware automation with human oversight for high-risk tasks.
  - Safe execution as a system-level invariant.
- Upgrade signal: add verification-aware evolution to agent OS architecture, especially for non-trivial self-modifying or self-improving systems.

## Gap Analysis: Current Agent OS Architect

The current `agent-os-architect` is strong in:
- meta-agent design
- 8-phase protocol
- skill generation and evaluation
- multi-agent orchestration
- production hardening

Latest research pushes beyond this in:
- explicit spec-code drift enforcement
- self-iteration and continuous agent learning
- safety-as-invariant at runtime
- typed repository memory and skill extraction
- event-boundary hierarchical memory for long-lived agents
- FaaS-based MCP orchestration
- explicit NFR and security guardrail patterns in agent context files

## Recommended Next-Level Upgrade Themes

### Theme A: Spec-Driven, Drift-Enforced Skill Engineering
- Add `Spec Growth Engine` as a mandatory stage in skill generation.
- Create spec graph nodes for `skill`, `tool`, `MCP`, `agent`, `evaluation`.
- Add drift gate checks in skill validation and merge workflows.

### Theme B: Self-Evolving Agent System Blueprint
- Add a self-improving pattern suite: Brainstorm, Develop, Evaluate, Evolve.
- Make self-iteration a first-class pattern in `REFERENCES/`.
- Add a `self-improving skill` template and a `self-iteration` agent architecture pattern.

### Theme C: Safety and Runtime Enforcement
- Add `SafeClaw-R` style runtime enforcement to `SKILL.md` and `references/SKILL_PATTERNS.md`.
- Add skill composition audit rules and safe counterpart generation.
- Add a new pattern: `Execution Graph Safety Invariant`.

### Theme D: Knowledge-Centric Memory and Skill Pattern Distillation
- Add `CommitDistill` typed memory pattern to agent memory architecture.
- Add `AutoRefine` experience pattern extraction to skill repository management.
- Add curated skill pattern memory units: Facts, Skills, Patterns, Expertise.

### Theme E: Hierarchical Asynchronous Agent Orchestration
- Add OmniAct-style architecture to `AGENT_ORCHESTRATION_PATTERNS.md`.
- Add explicit planning/memory/verification separation for long-lived systems.
- Add event-boundary compression and preemption as patterns.

### Theme F: FaaS-MCP & Stage-Based Workflow Patterns
- Add `FaaS-hosted MCP` guidance to MCP generator and deployment templates.
- Add `Stage Designer / Planner / Executor` workflow blueprint.
- Add cost/latency pattern selection guidance.

### Theme G: NFR-First Skill Context Files
- Update templates to include mandatory sections for security, performance, privacy, compliance.
- Add `Agent Context Guardrails` pattern to skill file scaffolding.
- Enforce `do_not_use_for` and `non-functional` sections in the generated SKILL.md.

## Proposed Deliverable
Create a new upgrade plan and pattern library document in `agent-os-architect/` with the following content:
1. Evidence-backed summary of latest 2026 research.
2. New higher-order patterns for `agent-os-architect`.
3. Upgrade roadmap for `SKILL.md`, `references/`, `assets/`, and `scripts/`.
4. A deep research mandate section to govern future updates.

## Next Step
Use this research summary as the source-of-truth before implementing the next advanced upgrade. The build phase should not begin until the following are complete:
- confirm which new patterns will be added to `SKILL.md`
- update templates with spec/diff enforcement and safety invariants
- extend agent orchestration and MCP patterns with hierarchical, FaaS, and self-improving flows
- add repository memory and skill extraction patterns to evaluation and agent memory sections

---

## References (2026)
- Spec Growth Engine: https://arxiv.org/abs/2606.27045
- AgentX (self-iteration): https://arxiv.org/abs/2606.26859
- OmniAct: https://arxiv.org/abs/2606.27251
- SafeClaw-R: https://arxiv.org/abs/2603.28807
- CommitDistill: https://arxiv.org/abs/2605.18284
- AutoRefine: https://arxiv.org/abs/2601.22758
- AgentX (FaaS MCP): https://arxiv.org/abs/2509.07595
- Hugging Face agent context study: https://huggingface.co/papers/trending
