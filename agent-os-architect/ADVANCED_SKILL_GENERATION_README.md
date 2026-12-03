# 🎯 ADVANCED SKILL GENERATION SYSTEM

**Version**: 1.2.0 (Expert/Enterprise Level)  
**Part of**: agent-os-architect v1.2.0  
**Status**: ✅ Production Ready

---

## 📚 WHAT'S IN THIS PACKAGE?

```
Advanced Skill Generation consists of:

1. ADVANCED_SKILL_GENERATION.md (24 KB)
   └─ Comprehensive framework for expert skill building
   
2. skill-composer.py (20 KB)
   └─ Python orchestrator for composing multiple skills
   
3. skill-validator.py (26 KB)
   └─ 40+ quality gate system with scoring
   
4. ADVANCED_SKILL_EXAMPLES.md (22 KB)
   └─ Worked examples: composition, versioning, validation
   
5. This README
   └─ Quick start and usage guide
```

**Total**: 112+ KB of production-grade skill generation infrastructure

---

## 🚀 QUICK START

### 1. Read the Framework

```bash
# Understand the philosophy and patterns
cat ADVANCED_SKILL_GENERATION.md

# Key sections:
#   - Skill Composition Patterns (A, B, C, D)
#   - Advanced System Prompt Engineering (5 layers)
#   - Nested & Recursive Skills
#   - Skill Versioning & Evolution
#   - Skill Validation & Quality Gates
#   - Advanced Skill Templates
#   - Meta-Skill Generator
```

### 2. Compose Skills (if needed)

```bash
# Compose 3 existing skills into 1
python scripts/skill-composer.py \
  --skills skill1.md skill2.md skill3.md \
  --output composed-skill.md

# Check composition type (sequential/parallel/conditional)
# Automatically detects and resolves conflicts
```

### 3. Validate Quality

```bash
# Run validator on any SKILL.md
python scripts/skill-validator.py my-skill.md

# Output:
#   - Overall score (0-100)
#   - Category breakdown (completeness, clarity, safety, etc.)
#   - Issues found with recommendations
#   - Exit code (0=production ready, 1-4=needs work)

# For strict enforcement (require 90+):
python scripts/skill-validator.py my-skill.md --strict
```

### 4. Study Examples

```bash
# Review 4 complete worked examples:
cat ADVANCED_SKILL_EXAMPLES.md

# Examples:
#   1. Composing 3 research skills → research-pipeline
#   2. Versioning: v1.0.0 → v1.1.0 → v1.2.0 → v2.0.0
#   3. Recursive skill (skill generator)
#   4. Applying quality gates (68 → 92/100)
```

---

## 🎨 SKILL COMPOSITION PATTERNS

### Pattern A: Sequential
```
Skill A → Skill B → Skill C → Output

Best for: Data pipelines (search → analyze → format)
Execution: Each skill waits for previous to complete
Example: research-pipeline (see Example 1)
```

### Pattern B: Parallel
```
      → Skill A →
Input → Skill B → Merge → Output
      → Skill C →

Best for: Independent analysis (multiple experts)
Execution: All skills run simultaneously
Example: Multi-aspect content review
```

### Pattern C: Conditional
```
INPUT → [ROUTER] → If A then Skill A
                 → If B then Skill B
                 → Else Skill C → OUTPUT

Best for: Different paths based on conditions
Execution: Choose 1 skill based on routing logic
Example: Simple/advanced/expert search based on complexity
```

### Pattern D: Hierarchical
```
Master Skill
├─ Sub-Skill 1
│  ├─ Sub-Skill 1.1
│  └─ Sub-Skill 1.2
├─ Sub-Skill 2
│  ├─ Sub-Skill 2.1
│  └─ Sub-Skill 2.2

Best for: Complex domain (e.g., agent factory)
Execution: Recursive structure with depth limits
Example: Meta-skill generator (see Example 3)
```

---

## 💡 SYSTEM PROMPT ENGINEERING (5 LAYERS)

### Layer 1: Role
```
Clear role statement with domain expertise and years of experience
"You are an expert {{domain}} specialist with {{years}} years of experience..."
```

### Layer 2: Task
```
Crystal-clear task definition with inputs/outputs
"Given {{input}} produce {{output}} with success criteria: {{metrics}}"
```

### Layer 3: Constitutional Guardrails
```
Explicit NEVER rules preventing misuse (5-8 items)
"NEVER 1: {{prohibited}} because {{reasoning}}"
"NEVER 2: {{prohibited}} because {{reasoning}}"
```

### Layer 4: Examples
```
In-context learning with 3-5 examples
- Good example
- Edge case
- What NOT to do (antipattern)
```

### Layer 5: Error Recovery
```
What to do when things go wrong
"If {{error}} try {{approach_A}}, if fails try {{approach_B}}"
```

**Complete template provided in ADVANCED_SKILL_GENERATION.md Section 2**

---

## ✅ QUALITY VALIDATION CHECKLIST

### 40+ Quality Checks Across 5 Categories

**Completeness (8 checks)**
- Role defined ✓
- Primary goal stated ✓
- Success metrics (≥3) ✓
- Inputs specified ✓
- Outputs specified ✓
- Tools listed ✓
- Error handling ✓
- Examples (≥3) ✓

**Clarity (5 checks)**
- No ambiguous pronouns
- No circular definitions
- Consistent terminology
- Logical organization (≥6 sections)
- Good formatting (<100 char lines)

**Safety (7 checks)**
- NEVER items (≥5) ✓
- Credential handling ✓
- Rate limiting ✓
- Error message safety ✓
- Escalation path ✓
- Audit logging ✓
- Operational guardrails ✓

**Functionality (6 checks)**
- Valid input handling ✓
- Invalid input rejection ✓
- Error recovery ✓
- Timeout handling ✓
- Retry logic ✓
- Output format compliance ✓

**Testability (5 checks)**
- Unit tests (≥3) ✓
- Integration tests ✓
- Example inputs ✓
- Expected outputs documented ✓
- Failure cases documented ✓

### Quality Score Tiers

```
90-100:  ✅ PRODUCTION READY
         → Deploy immediately with confidence

80-89:   ✓ GOOD
         → One more review recommended

70-79:   ⚠️  ACCEPTABLE
         → Improvements needed before production

60-69:   🔧 DRAFT
         → Significant work required

<60:     ❌ INCOMPLETE
         → Not ready, start over or major revisions
```

---

## 📖 VERSIONING STRATEGY

### Version Format: MAJOR.MINOR.PATCH-STABILITY

```
1.0.0-stable       # Production ready
1.1.0-stable       # Minor improvements, backward compatible
1.2.1-stable       # Bug fix only
2.0.0-beta         # Major version, under testing
2.0.0-rc1          # Release candidate
2.0.0-dev          # Development version
```

### Upgrade Paths

```
1.0.0 ──→ 1.1.0 ──→ 1.2.0 ──→ 1.2.1 ──→ 2.0.0-beta ──→ 2.0.0
(auto)    (auto)    (auto)    (auto)      (manual)        (manual)

Within same major: Auto-upgrade (backward compatible)
Between majors: Manual (breaking changes)
```

### Breaking Changes Require

- Migration guide
- Deprecation warnings in previous version
- Support timeline for old version
- Clear upgrade instructions

**See Example 2 in ADVANCED_SKILL_EXAMPLES.md for full versioning walkthrough**

---

## 🔄 SKILL COMPOSITION WORKFLOW

### Step-by-Step

```
1. ANALYZE
   ├─ List component skills
   ├─ Check versions
   └─ Review capabilities

2. DETECT CONFLICTS
   ├─ Tool conflicts (duplicates)
   ├─ Role conflicts (contradictions)
   └─ NEVER item violations

3. PLAN COMPOSITION
   ├─ Determine type (sequential/parallel/conditional/hierarchical)
   ├─ Build dependency graph
   ├─ Generate execution order
   └─ Validate no cycles

4. COMPOSE
   ├─ Merge roles
   ├─ Merge goals
   ├─ Combine tools
   ├─ Unify NEVER items
   ├─ Aggregate examples
   └─ Generate composed SKILL.md

5. VALIDATE
   ├─ Run 40+ quality checks
   ├─ Achieve ≥85/100 score
   ├─ Fix issues
   └─ Certify production readiness

6. PACKAGE
   ├─ Create skill manifest
   ├─ Generate documentation
   └─ Publish to registry
```

### Example Command

```bash
python scripts/skill-composer.py \
  --skills \
    pubmed-search.md \
    paper-analyzer.md \
    report-formatter.md \
  --output research-pipeline.md

# Output:
# ✓ Parsed 3 skills
# ✓ No tool conflicts
# ✓ Composition type: sequential
# ✓ Execution plan: pubmed-search → paper-analyzer → report-formatter
# ✓ Composed skill: research-pipeline
# ✓ Quality score: 92/100
# ✓ Written to research-pipeline.md
```

---

## 🧪 NESTED & RECURSIVE SKILLS

### When to Use Recursion

```
✅ Good uses:
   - Skill generator that makes skills
   - Domain decomposition (AI → Alignment, Security, etc.)
   - Hierarchical analysis (entire field → areas → topics → specific)
   - Self-improving systems

❌ Avoid:
   - Simple linear pipelines (use sequential composition)
   - Circular dependencies (will infinite loop)
   - More than 3-5 levels deep (hits diminishing returns)
```

### Depth Limit Safety

```yaml
recursion_settings:
  max_depth: 5          # Stop after 5 levels
  max_branching: 3      # At most 3 branches per level
  timeout_per_level: 30s
  
If max depth reached:
  → Stop recursion
  → Synthesize current results
  → Log incomplete branches
  → Suggest manual deeper analysis
```

**See Example 3 in ADVANCED_SKILL_EXAMPLES.md for skill generator**

---

## 🛠️ PYTHON API EXAMPLES

### Compose Skills Programmatically

```python
from skill_composer import SkillComposerOrchestrator

orchestrator = SkillComposerOrchestrator()

success = orchestrator.run(
  skill_files=['skill1.md', 'skill2.md', 'skill3.md'],
  output_file='composed.md'
)

if success:
  print("✅ Composition successful!")
else:
  print("❌ Composition failed!")
```

### Validate Skills Programmatically

```python
from skill_validator import SkillValidator

validator = SkillValidator('my-skill.md')
result = validator.validate()

print(f"Score: {result.overall_score}/100")
print(f"Quality Level: {result.quality_level}")
print(f"Issues: {len(result.failed_checks)}")

for check in result.failed_checks:
  print(f"  - {check.name}: {check.message}")
```

### Parse Skills Programmatically

```python
from skill_parser import SkillParser

parser = SkillParser('my-skill.md')
skill = parser.parse_file('my-skill.md')

print(f"Name: {skill.name}")
print(f"Version: {skill.version}")
print(f"Role: {skill.role}")
print(f"Tools: {skill.tools}")
```

---

## 📊 QUALITY ASSESSMENT WORKFLOW

### Three-Pass Validation

```
PASS 1: Auto-Check (script)
  - Run skill-validator.py
  - Get score + recommendations
  - Document issues

PASS 2: Manual Review (human)
  - Review failed checks
  - Fix documentation gaps
  - Add missing examples

PASS 3: Final Validation (script)
  - Re-run validator
  - Confirm ≥85/100
  - Certify production ready

Success: Score ≥85/100 → ✅ PRODUCTION READY
```

### Example Flow (68 → 92/100)

```
Initial Score: 68/100 (DRAFT)
  ├─ Completeness: 61% ❌
  ├─ Safety: 42% ❌
  └─ Functionality: 67% ❌

Fix Issues:
  ├─ Add missing NEVER items (3 → 8)
  ├─ Add input/output specs
  ├─ Add error handling
  └─ Add more examples (2 → 5)

After Fixes: 92/100 (PRODUCTION READY)
  ├─ Completeness: 95% ✅
  ├─ Safety: 95% ✅
  └─ Functionality: 90% ✅
```

**See Example 4 in ADVANCED_SKILL_EXAMPLES.md for detailed walkthrough**

---

## 📋 TEMPLATES PROVIDED

### 1. Data Processing Skill
```
For ETL, transformation, validation workflows
Includes: input validation, error recovery, output format
```

### 2. Decision-Making Skill
```
For judgment calls, routing, evaluation workflows
Includes: decision framework, reasoning, alternatives considered
```

### 3. Analytical Skill
```
For statistical analysis, research, investigation workflows
Includes: methodology, evidence, confidence levels, caveats
```

### 4. Sequential Composition
```
For pipeline workflows (A → B → C)
```

### 5. Parallel Composition
```
For independent analysis (A ∥ B ∥ C → Merge)
```

### 6. Conditional Composition
```
For routing workflows (If/Then/Else)
```

### 7. Hierarchical Composition
```
For nested workflows with sub-skills
```

---

## 🚦 WORKFLOW: From Idea to Production

```
1. START
   └─ Have an idea for a skill

2. DESIGN (use templates)
   ├─ Define role, goal, success metrics
   ├─ Specify inputs/outputs
   ├─ List NEVER items (≥5)
   └─ Plan composition (if multi-component)

3. DRAFT SKILL.MD
   ├─ Write initial SKILL.md (use template)
   ├─ Add examples (≥3)
   ├─ Define error handling
   └─ Create test cases (≥5)

4. COMPOSE (if needed)
   ├─ Use skill-composer.py
   ├─ Merge components
   ├─ Resolve conflicts
   └─ Generate unified SKILL.md

5. VALIDATE
   ├─ Run skill-validator.py
   ├─ Review issues
   ├─ Fix gaps
   ├─ Re-validate
   └─ Until score ≥85/100

6. VERSION
   ├─ Set version: 1.0.0-stable
   ├─ Document changes
   ├─ Create manifest
   └─ Ready for production

7. PUBLISH
   ├─ Add to skill registry
   ├─ Create documentation
   ├─ Set up monitoring
   └─ ✅ In production!

8. EVOLVE
   ├─ Collect feedback
   ├─ Plan improvements
   ├─ v1.1.0 → v1.2.0 → v2.0.0
   └─ Repeat from step 3
```

---

## 🔗 INTEGRATION WITH agent-os-architect

This advanced skill generation system is **Phase 3** of the complete agent-os-architect:

```
Phase 1: Intent Analysis
Phase 2: Requirements Generation
Phase 3: ⚙️ ADVANCED SKILL GENERATION (YOU ARE HERE)
         ├─ Composition
         ├─ Prompting
         ├─ Versioning
         ├─ Validation
         └─ Quality Gates
Phase 4: Agent Specification
Phase 5: Full System Generation
Phase 6: Evaluation & Testing
Phase 7: Production Deployment
Phase 8: Packaging & Delivery
```

---

## 📖 FULL DOCUMENTATION INDEX

```
ADVANCED_SKILL_GENERATION.md (primary)
├─ Section 1: Skill Composition Patterns (A, B, C, D)
├─ Section 2: System Prompt Engineering (5 layers)
├─ Section 3: Nested & Recursive Skills
├─ Section 4: Skill Versioning & Evolution
├─ Section 5: Skill Validation & Quality Gates
├─ Section 6: Composition Framework
├─ Section 7: Advanced Skill Templates (3 types)
├─ Section 8: Meta-Skill Generator
├─ Section 9: Composition & Execution Patterns
├─ Section 10: Skill Marketplace & Versioning

ADVANCED_SKILL_EXAMPLES.md (practical)
├─ Example 1: Composing 3 research skills
├─ Example 2: Skill versioning (v1.0 → v2.0)
├─ Example 3: Recursive skill (skill generator)
├─ Example 4: Applying quality gates (68 → 92/100)

Scripts (Python)
├─ skill-composer.py (8 classes, 20 KB)
├─ skill-validator.py (6 validators, 40 checks, 26 KB)
└─ skill-parser.py (included in composer)

This README
└─ Quick start, patterns, API examples, workflows
```

---

## ❓ FAQ

**Q: When should I compose skills?**  
A: When you want to create a larger workflow from 2-5 existing skills. Use when skills naturally pipeline together (A outputs what B needs).

**Q: When should I use recursion?**  
A: For meta-skills (skills that make skills) or hierarchical decomposition. Limit to 3-5 levels deep.

**Q: What score do I need to publish?**  
A: Minimum 85/100. Recommended 92/100 for enterprise use.

**Q: How do I handle breaking changes?**  
A: Jump major version (v1.x → v2.0.0-beta). Provide migration guide. Keep v1.x supported for 6+ months.

**Q: Can I skip validation?**  
A: No. Quality validation is mandatory for production skills.

**Q: How often should I version?**  
A: Minor bump (v1.1 → v1.2) for new features. Patch bump (v1.2.0 → v1.2.1) for bug fixes. Major bump (v1 → v2) only for breaking changes.

**Q: What if validation finds issues?**  
A: Fix them. Common issues: missing NEVER items, incomplete examples, no error handling. The validator suggests fixes.

---

## 🎓 LEARNING PATH

### Beginner
1. Read ADVANCED_SKILL_GENERATION.md (skim sections 1-2)
2. Review Example 1 (simple composition)
3. Try skill-validator.py on a sample skill

### Intermediate
1. Read full ADVANCED_SKILL_GENERATION.md
2. Review Examples 1-2 (composition + versioning)
3. Try skill-composer.py to compose 2-3 skills
4. Improve a skill from 70/100 to 85/100

### Advanced
1. Study all sections deeply
2. Review all 4 examples
3. Design recursive skill
4. Build meta-skill generator
5. Contribute new patterns/templates

---

## 🤝 CONTRIBUTING

Have a new composition pattern? New validation check? Better template?

Add to ADVANCED_SKILL_GENERATION.md and create example in ADVANCED_SKILL_EXAMPLES.md.

---

## 📝 LICENSE

This is part of agent-os-architect v1.2.0 (production-grade, MIT license compatible)

---

**Last Updated**: 2026-06-23  
**Status**: ✅ Production Ready  
**Maintained by**: agent-os-architect team

**Next Steps**: 
- Try skill-composer.py on your existing skills
- Run skill-validator.py on 3 sample skills
- Create 1 composed skill following Example 1
- Read ADVANCED_SKILL_GENERATION.md Section 7 for advanced templates
