# 📈 STARTUP PATTERNS

Frameworks for turning ideas into startup-ready agent systems.

## Pattern 1: Problem-Solution Fit

**Use**: Validate the core customer problem and solution.

```yaml
startup:
  hypothesis: "Customers need {problem}"
  solution: "We provide {feature}"
  evidence: "{customer interview summary}"
```

Key points:
- Focus on user pain
- Validate with customer interviews
- Build minimum viable functionality

---

## Pattern 2: Product-Led Growth

**Use**: Build a product that drives adoption through value.

```yaml
growth:
  engine: "product-led"
  activation: "Aha moment within first 3 actions"
  retention: "Daily active use > 20%"
```

Key points:
- Deliver instant value
- Reduce friction
- Track adoption metrics

---

## Pattern 3: Platform and Ecosystem

**Use**: Enable third-party skill or tool extensions.

```yaml
platform:
  api: "public or partner APIs"
  plugins: "skill/plugin marketplace"
  governance: "security and usage policies"
```

Key points:
- Encourage integrations
- Enforce safety boundaries
- Provide clear developer docs

---

## Pattern 4: MVP to Scale

**Use**: Start with a focused use case and expand.

```yaml
phases:
  - MVP: "Core feature and user feedback"
  - Growth: "Add adjacent capabilities"
  - Scale: "Introduce automation and tooling"
```

Key points:
- Start narrow
- Expand based on evidence
- Keep architecture modular

---

## Pattern 5: Research Commercialization

**Use**: Turn academic or technical research into a product.

```yaml
research:
  input: "paper or dataset"
  extraction: "key insights and workflows"
  product: "agentic solution"
```

Key points:
- Extract tangible value from research
- Build a reproducible workflow
- Validate with target users

---

## Pattern 6: Risk-Managed Launch

**Use**: Deploy agent systems with safety and compliance.

```yaml
launch:
  compliance: "data privacy, security"
  safety: "human review for high-risk actions"
  monitoring: "real-time alerts"
```

Key points:
- Define guardrails early
- Monitor behavior after launch
- Iterate with controlled releases
