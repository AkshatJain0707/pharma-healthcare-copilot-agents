# 🌐 MCP TEMPLATE

Use this template to define Model Context Protocol (MCP) servers for safe, reusable integration.

---

## MCP Overview

### Name
{mcp-name}

### Description
{Brief description of the MCP service}

### Version
1.0.0

### Type
{database | rest_api | file_storage | communication | monitoring | auth}

### Purpose
{What this MCP enables the agent system to do}

---

## Authentication

```yaml
authentication:
  type: "{api_key | oauth2 | bearer_token | service_account}"
  credential_env_var: "{ENV_VAR_NAME}"
  scopes: ["{optional scopes}"]
  permission_level: "{read | write | admin}"
```

---

## Tools

```yaml
tools:
  - name: "{tool_name}"
    description: "{Tool purpose}"
    params:
      - name: "{param_name}"
        type: "{string | number | boolean | object | array}"
        required: true
        description: "{Parameter description}"
    returns: "{Return schema or type}"
    requires_approval: {true | false}
```

---

## Rate Limiting & Resilience

```yaml
rate_limiting:
  strategy: "token_bucket | fixed_window | sliding_window"
  requests_per_minute: {number}
  concurrent_requests: {number}
  backoff_strategy: "exponential | linear"
  max_retries: {number}
  timeout_seconds: {number}
```

```yaml
resilience:
  circuit_breaker:
    failure_threshold: {number}
    reset_timeout_seconds: {number}
  fallback_behavior: "{cache | degrade | human_review}"
```

---

## Error Handling

```yaml
error_handling:
  - status: 429
    message: "Rate limited - retry later"
  - status: 401
    message: "Unauthorized - check credentials"
  - status: 500
    message: "Server error - retry with backoff"
  - status: 400
    message: "Invalid request - validate inputs"
```

---

## Operational Metrics

```yaml
operational_metrics:
  latency_p95: "{target}"
  availability: "{target}%"
  request_success_rate: "{target}%"
  error_rate: "{target}%"
```

---

## Security

- encrypt data in transit and at rest
- redact sensitive metadata
- log with privacy-preserving fields
- enforce least privilege

---

## Deployment Notes

- Use environment variables for all secrets
- Enable audit logging for all tool calls
- Use health checks on every endpoint
- Version the MCP schema and tools
