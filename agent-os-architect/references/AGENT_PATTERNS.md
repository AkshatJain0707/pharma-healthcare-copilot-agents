# 🤖 AGENT PATTERNS

Advanced agent pattern library for building meta-agent systems.

## Pattern 1: Single Agent + Toolset

**Use**: Small domain, low integration, simple reasoning.

```yaml
agent:
  type: single
  role: "Solve one clearly defined problem"
  tools:
    - knowledge_base
    - search_api
    - calculator
```

Advantages:
- Fast to build
- Low operational complexity
- Minimal orchestration

Limitations:
- Limited specialization
- Harder to maintain as complexity grows

---

## Pattern 2: Coordinator + Specialists

**Use**: Domain decomposition, specialist expertise, modular scaling.

```yaml
architecture:
  type: coordinator_specialist

coordinator:
  role: "Route requests, aggregate results, manage quality"

specialists:
  - domain_expert
  - data_processor
  - compliance_checker
```

Advantages:
- Clear responsibility boundaries
- Easier to update specialists independently
- Stronger quality control

Limitations:
- More orchestration overhead
- Higher latency than single-agent

---

## Pattern 3: Quality Gate Pipeline

**Use**: High-stakes outputs and enterprise-grade correctness.

```yaml
pipeline:
  - generator
  - technical_validator
  - clarity_reviewer
  - security_auditor
  - final_approver
```

Advantages:
- Multiple validation layers
- Stronger output quality
- Explicit failure recovery

Limitations:
- Increased cost and execution time

---

## Pattern 4: Load-Balanced Swarm

**Use**: Redundancy, fault tolerance, confidence through voting.

```yaml
swarm:
  instances: 3
  routing: least_loaded
  consensus: majority_vote
```

Advantages:
- High availability
- Consensus-based confidence
- Resilience to single-agent failures

Limitations:
- Costly
- Requires consensus arbitration

---

## Pattern 5: Hierarchical Manager-Worker

**Use**: Large, multi-step problem solving with decomposition.

```yaml
hierarchy:
  manager:
    role: task_decomposition
  workers:
    - specialist_1
    - specialist_2
    - validator
```

Advantages:
- Scalable task decomposition
- Dynamic work assignment
- Strong coordination

Limitations:
- Complexity in manager logic
- Risk of manager bottleneck

---

## Pattern 6: Self-Evolving Loop

**Use**: Continuous improvement and autonomous evolution.

```yaml
loop:
  - execute
  - evaluate
  - propose_improvements
  - apply_changes
  - verify
```

Advantages:
- Learns from failures
- Captures improvement signals
- Enables autonomous optimization

Limitations:
- Requires careful safety guardrails
- Can drift without verification

---

## Pattern 7: Resource-Aware Hybrid

**Use**: Cost-sensitive systems and mixed model stacks.

```yaml
resource_manager:
  - select_small_model_for_simple_tasks
  - select_large_model_for_critical_tasks
  - use_local_models_when_possible
```

Advantages:
- Cost control
- Mixed-model flexibility
- Better performance under load

Limitations:
- Increased scheduling complexity
- Model selection logic required

---

## Pattern 8: Safety Execution Graph

**Use**: Runtime mediation and action-level safety enforcement.

```yaml
execution_graph:
  - proposed_action
  - risk_score
  - safe_counterpart_validation
  - execution_permission
```

Advantages:
- Enforces safety invariant across execution
- Prevents credential/external action abuse
- Supports third-party skill ecosystems safely

Limitations:
- Adds runtime latency
- Requires explicit action modeling

---

## Pattern Selection

Choose a pattern based on:
- Problem complexity
- Required specialization
- Quality expectations
- Cost sensitivity
- Safety requirements

Example:
- Complex research system → Pattern 2 + Pattern 3 + Pattern 6
- High-volume customer support → Pattern 4 + Pattern 11 (cost-aware routing from orchestration)
- Safety-critical workflow → Pattern 3 + Pattern 8 + Pattern 16 (Spec Growth Engine)
