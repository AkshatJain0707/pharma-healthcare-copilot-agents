# Agent OS Architect — Architecture Patterns Reference

## Pattern 1: Single Agent + Built-in Tools (Simplest)

```
User → Agent (with Claude function calling) → Response
```

**Use when:**
- Simple domain (FAQ, document analysis, data transformation)
- No external service required
- Response time critical (<2s)

**Example: Document Analyzer**
```
User: "Summarize this PDF"
  ↓
Agent: (reads PDF, uses built-in text analysis)
  ↓
Response: Summary
```

---

## Pattern 2: Agent + Single MCP (Integration)

```
User → Agent 
        ├─ Receives query
        ├─ Calls MCP tool
        └─ Returns response
  ↓
MCP Server (external service)
  ↓
External API (Slack, DB, etc.)
  ↓
Response back through MCP → Agent → User
```

**Use when:**
- Single external service integration (Slack, database, API)
- Agent orchestrates the integration
- Simple sequential flow

**Example: Slack Message Analyzer**
```
User: "Analyze sentiment in #marketing channel"
  ↓
Agent: Routes to Slack MCP
  ↓
MCP: Calls Slack API, gets messages
  ↓
Agent: Analyzes sentiment
  ↓
Response: Sentiment report
```

---

## Pattern 3: Multi-Agent Coordinator (Horizontal Scaling)

```
User Query → Coordinator Agent
             ├─→ Specialist Agent 1 (task type A)
             ├─→ Specialist Agent 2 (task type B)
             └─→ Specialist Agent 3 (task type C)
             ↓
         Aggregator Agent
             ↓
         Response
```

**Use when:**
- Multiple different tasks to handle (e.g., search + analysis + formatting)
- Specialist agents work in parallel
- Need to merge results at end

**Example: Research System**
```
User: "Compare CRISPR vs. gene therapy"
  ↓
Coordinator: "This is a comparison task"
  ↓
Routes in parallel:
├─→ Literature Searcher (PubMed MCP)
│   └─ Finds CRISPR papers
├─→ Literature Searcher (PubMed MCP)
│   └─ Finds gene therapy papers
└─→ Data Quality Validator
    └─ Checks sources
  ↓
Aggregator: Merges findings
  ↓
Response: Comparative analysis
```

---

## Pattern 4: Multi-Agent Hierarchical (Vertical Scaling)

```
User → Master Agent
       ├─→ Decision Layer
       │   (classify request → route to right specialist)
       │
       ├─→ Specialist Layer
       │   ├─→ Domain Expert 1 (medicine)
       │   ├─→ Domain Expert 2 (pharma)
       │   └─→ Domain Expert 3 (business)
       │
       └─→ Quality Layer
           ├─→ Fact Checker
           ├─→ Risk Assessor
           └─→ Formatter
```

**Use when:**
- Complex multi-step reasoning with multiple layers
- Quality gates needed between layers
- High confidence requirements

**Example: PharmaIntel Startup Analysis**
```
User: "Assess Moderna's competitive position"
  ↓
Master → Decision: "Competitor intelligence task"
  ↓
Routes to Specialist Layer:
├─→ Patent Expert (patent MCP)
├─→ Clinical Trial Expert (CT MCP)
├─→ Pharma Business Expert (skill: pharma-strategy)
  ↓
Collects findings
  ↓
Routes to Quality Layer:
├─→ Fact Checker (verify claims)
├─→ Risk Assessor (identify threats)
└─→ Formatter (structure output)
  ↓
Response: Intelligence report + risk assessment
```

---

## Pattern 5: Multi-Agent Swarm (Parallel Equal Agents)

```
User Query → Swarm Coordinator
             ├─→ Agent 1 (search)
             ├─→ Agent 2 (analysis)
             ├─→ Agent 3 (enrichment)
             ├─→ Agent 4 (validation)
             └─→ Agent 5 (formatting)
             ↓
         Aggregation & Voting
             ↓
         Response
```

**Use when:**
- Many parallel tasks of equal importance
- Need consensus/voting mechanism
- Fault tolerance important

**Example: Content Analysis**
```
User: "Analyze this article from 5 angles"
  ↓
Swarm Coordinator spawns 5 agents:
├─→ Agent: Sentiment analysis
├─→ Agent: Topic extraction
├─→ Agent: Fact checking
├─→ Agent: Bias detection
└─→ Agent: Readability assessment
  ↓
Aggregates: Vote on confidence, merge findings
  ↓
Response: Multi-dimensional analysis
```

---

## Pattern 6: Sequential Chain (Pipeline)

```
User Input
  ↓
Agent 1: Preprocessing
  ↓
Agent 2: Core transformation
  ↓
Agent 3: Validation
  ↓
Agent 4: Output formatting
  ↓
User Response
```

**Use when:**
- Step-by-step process with dependencies
- Each step builds on previous
- Clear failure points

**Example: Document Translation Workflow**
```
User: "Translate and summarize this medical paper"
  ↓
Agent 1: Parse PDF (extract structure)
  ↓
Agent 2: Translate text (English → French)
  ↓
Agent 3: Validate medical terminology (compliance)
  ↓
Agent 4: Summarize key findings
  ↓
Agent 5: Format output
  ↓
Response: Translated summary
```

---

## Pattern 7: Dynamic Routing (Intent-Based)

```
User Query
  ↓
Router Agent (classify intent)
  ├─ Intent: "Search" → Route to Searcher Agent
  ├─ Intent: "Analysis" → Route to Analyzer Agent
  ├─ Intent: "Question" → Route to Q&A Agent
  ├─ Intent: "Report" → Route to Report Generator
  └─ Intent: "Unknown" → Route to Clarification Agent
  ↓
Specialist agent handles
  ↓
Response
```

**Use when:**
- Multiple different types of requests
- Each type needs different handling
- No one agent fits all

**Example: PubMed Research Assistant**
```
User: "Search for CRISPR papers published in 2024"
  ↓
Router: "This is a search intent"
  ↓
Routes to: Search Agent with PubMed MCP
  ↓
Response: List of papers

User: "Analyze these 3 papers"
  ↓
Router: "This is an analysis intent"
  ↓
Routes to: Analysis Agent with paper-analysis SKILL
  ↓
Response: Comparative analysis
```

---

## Pattern 8: Loop/Iterative Refinement

```
User Input
  ↓
Agent v1: Generate initial result
  ↓
Validator Agent: Check quality
  ├─ PASS → Output
  └─ FAIL → Return to Agent v1 with feedback
    ↓
  Agent v2: Refine based on feedback
    ↓
  Loop until PASS
```

**Use when:**
- Quality requirements high
- Output needs iterative improvement
- User feedback in loop

**Example: Research Report Generator**
```
User: "Generate a competitive intelligence report"
  ↓
v1: Generate initial report
  ↓
Validator: Check for hallucinations, cite verification
  ├─ Found issues → Feedback to agent
  ├─ Agent v2: Refine with cited sources
  └─ Loop until validation passes
  ↓
Response: Verified report
```

---

## Pattern 9: Fan-Out / Fan-In (Batch Processing)

```
Input: [Item1, Item2, Item3, ..., ItemN]
  ↓
Fan-Out: Distribute to multiple agents
├─→ Agent1 processes Item1
├─→ Agent2 processes Item2
├─→ Agent3 processes Item3
└─→ AgentN processes ItemN
  ↓
Fan-In: Collect all results
  ↓
Aggregator: Merge and format
  ↓
Output: Combined results
```

**Use when:**
- Processing batch of similar items
- Parallelization possible
- Results need aggregation

**Example: Batch Paper Analysis**
```
Input: [Paper1, Paper2, Paper3, ..., Paper50]
  ↓
Fan-Out: Distribute to 5 analysis agents
├─→ Agent A processes Papers 1-10
├─→ Agent B processes Papers 11-20
├─→ Agent C processes Papers 21-30
├─→ Agent D processes Papers 31-40
└─→ Agent E processes Papers 41-50
  ↓
Fan-In: Collect 50 analyses
  ↓
Aggregator: Merge into meta-analysis
  ↓
Output: Synthesis of all 50 papers
```

---

## Pattern 10: Human-in-the-Loop

```
Agent generates output
  ↓
Quality Gate: Is confidence ≥ 95%?
├─ YES → Output to user
└─ NO → Route to human review
    ↓
    Human expert reviews
    ├─ Approves → Output
    ├─ Rejects → Send back to agent with feedback
    └─ Clarifies → Send to agent with guidance
      ↓
    Agent v2: Process with human input
      ↓
    Loop until approved
```

**Use when:**
- High consequence decisions
- Legal/medical/financial implications
- Need audit trail

**Example: Drug Efficacy Assessment**
```
Agent: Analyzes trial data → Predicts efficacy
  ↓
Quality Gate: Confidence ≥ 95%?
├─ YES (95%+) → Publish findings
└─ NO (<95%) → Route to medical expert
    ↓
    Medical expert reviews reasoning
    ├─ Approves → Publish
    ├─ Rejects → Mark as inconclusive
    └─ Asks for more data → Agent reruns
```

---

## Decision Matrix: Which Pattern?

| Scenario | Pattern | Reason |
|----------|---------|--------|
| Simple FAQ | Single Agent | No external integration needed |
| Slack bot | Agent + MCP | One external service |
| Research assistant (search + analyze) | Multi-Agent Coordinator | Parallel tasks to merge |
| PharmaIntel (complex reasoning) | Hierarchical | Multiple reasoning layers |
| Batch processing 1000 items | Fan-Out/Fan-In | Parallelization advantage |
| Medical decision | Human-in-the-Loop | High consequence, needs review |
| Different request types | Dynamic Routing | Route based on intent |
| Iterative refinement needed | Loop/Iterative | Quality gates |
| Many equal parallel tasks | Swarm | Consensus/redundancy |
| Step-by-step process | Sequential Chain | Dependencies between steps |

---

## Antipatterns (What NOT to do)

### ❌ Antipattern 1: Single Agent for Everything
**Problem**: One agent tries to handle search + analysis + formatting + validation
**Result**: Poor performance, wrong answers, slow
**Fix**: Use Pattern 3 (Coordinator) with specialists

### ❌ Antipattern 2: All Agents Run Simultaneously
**Problem**: Launch all 10 agents even when only 2 needed
**Result**: Wasted tokens, conflicting answers, slow
**Fix**: Use Dynamic Routing (Pattern 7) to activate only needed agents

### ❌ Antipattern 3: No Quality Gates
**Problem**: Agent output goes directly to user without validation
**Result**: Hallucinations published, bad data propagated
**Fix**: Use Human-in-the-Loop (Pattern 10) with confidence gates

### ❌ Antipattern 4: No Error Recovery
**Problem**: When MCP fails, entire system fails
**Result**: Downtime, poor user experience
**Fix**: Add retry logic, fallback paths, error handling in Phase 7

### ❌ Antipattern 5: Circular Agent Dependencies
**Problem**: Agent A calls Agent B which calls Agent C which calls Agent A
**Result**: Infinite loops, resource exhaustion
**Fix**: Design DAG (directed acyclic graph) of agent calls, no cycles

---

## Multi-Agent Communication Patterns

### Request/Response Pattern
```
Agent A → Request Message → Agent B
Agent B → Response Message → Agent A
```
Simplest, good for direct queries.

### Event-Driven Pattern
```
Agent A emits event
  ↓
Event queue
  ↓
Agent B, C, D subscribe and react
```
Loose coupling, good for independent agents.

### State Sharing Pattern
```
Shared State Store (KV cache)
  ↓
Agent A reads/writes
Agent B reads/writes
Agent C reads/writes
```
Good for collaborative tasks, needs coordination.

### Pub/Sub Pattern
```
Agent A publishes to topic "research"
Agent B subscribes to "research"
Agent C subscribes to "research"
```
Many subscribers, flexible routing.

---

**End Architecture Patterns Reference**
