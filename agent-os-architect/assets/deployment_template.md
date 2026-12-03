# 🛡️ DEPLOYMENT TEMPLATE

Use this template to design production deployment and operations for agent systems.

---

## Deployment Overview

### Environment
- {Production | Staging | QA | Dev}
- Cloud provider: {AWS | GCP | Azure | Other}
- Deployment model: {serverless | containers | VM}

### Release Strategy
- {blue-green | canary | rolling | immediate}
- Rollback plan: {How to revert safely}

---

## Infrastructure

### Components
- Agent runtime: {service or container}
- MCP services: {list}
- Database: {service}
- Monitoring: {service}

### Scaling
- autoscaling triggers: {CPU, latency, queue depth}
- min_instances: {number}
- max_instances: {number}
- cool_down: {seconds}

---

## Monitoring & Alerts

### Metrics
- latency_p50: {target}
- latency_p95: {target}
- error_rate: {target}
- throughput: {target}
- queue_depth: {target}

### Alerts
- error_rate > {threshold}%
- latency_p95 > {threshold}
- service_unavailable
- failed_health_checks

---

## Logging & Observability

- Structured logs for all agent and MCP calls
- Correlate trace IDs across agent chains
- Store logs for {retention period}
- Redact sensitive data from logs

---

## Security

- Use environment variables for all secrets
- Enforce least privilege on services
- Scan dependencies for vulnerabilities
- Apply network segmentation where possible

---

## Operational Runbook

### Incident Response
- Step 1: Identify service degradation
- Step 2: Check health and logs
- Step 3: Roll back if needed
- Step 4: Notify stakeholders

### Postmortem
- Document root cause
- Capture action items
- Validate fix in staging
- Update runbook
