# MCP Patterns Reference — Interoperability-First Integration

## MCP Pattern 1: Simple Database MCP

```yaml
name: "database-postgres"
description: "PostgreSQL database access with query builder"
version: "1.0.0"

authentication:
  type: "POSTGRES_CONN_STRING"
  env_var: "POSTGRES_URL"
  format: "postgresql://user:password@host:port/database"

tools:
  - name: "execute_query"
    description: "Execute SQL query and return results"
    params:
      query:
        type: "string"
        description: "SQL query to execute"
      limit:
        type: "integer"
        default: 100
        description: "Max rows to return"
    returns:
      type: "array"
      items:
        type: "object"
    error_handling:
      syntax_error: "Return SQL syntax error with line number"
      connection_error: "Return connection status, retry once"
      timeout: "Abort after 30s, return partial results"

  - name: "list_tables"
    description: "List all tables in database"
    returns:
      type: "array"
      items:
        - name: "string"
        - columns: "array"
        - row_count: "integer"

rate_limiting:
  queries_per_second: 10
  max_concurrent: 5
  backoff: "exponential"

security:
  - NEVER allow DROP or TRUNCATE commands
  - NEVER allow access to credentials table
  - VALIDATE all input parameters
  - LOG all queries with timestamp
  - MASK sensitive columns in output
```

**Use when:** Need direct database access from agents

---

## MCP Pattern 2: REST API Integration MCP

```yaml
name: "pubmed-api"
description: "PubMed literature search and retrieval"
version: "1.0.0"

authentication:
  type: "API_KEY"
  env_var: "PUBMED_API_KEY"
  setup_url: "https://www.ncbi.nlm.nih.gov/account/"

base_url: "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

tools:
  - name: "search"
    description: "Search PubMed for papers"
    params:
      query:
        type: "string"
        required: true
      max_results:
        type: "integer"
        default: 10
        minimum: 1
        maximum: 1000
      filters:
        type: "object"
        properties:
          year_from:
            type: "integer"
          year_to:
            type: "integer"
          language:
            type: "string"
            enum: ["eng", "fre", "ger"]
    returns:
      type: "object"
      properties:
        results:
          type: "array"
          items:
            - pmid: "string"
            - title: "string"
            - abstract: "string"
            - authors: "array"
            - publication_date: "string"
            - journal: "string"
        total_count: "integer"

  - name: "get_full_text"
    description: "Retrieve full paper text"
    params:
      pmid:
        type: "string"
        required: true
    returns:
      type: "object"
      properties:
        pmid: "string"
        full_text: "string"
        pdf_url: "string"
        availability: "string" (free|paid|restricted)

rate_limiting:
  requests_per_second: 3
  daily_limit: 5000
  backoff: "exponential (1s → 2s → 4s → 8s)"

error_handling:
  429: "Rate limited - implement backoff"
  404: "Paper not found - return null gracefully"
  503: "Service unavailable - retry with increased backoff"
  timeout: "Wait 60s then fail gracefully"

security:
  - DO NOT cache credentials
  - USE environment variable references only
  - LOG all API calls (without API key)
  - RATE LIMIT to avoid overwhelming external service
```

**Use when:** Integrating with REST APIs (PubMed, Twitter, Reddit, etc.)

---

## MCP Pattern 3: File System MCP

```yaml
name: "file-storage"
description: "Google Drive / S3 file access and management"
version: "1.0.0"

authentication:
  type: "OAUTH2" (for Google Drive) or "AWS_CREDENTIALS" (for S3)
  scopes:
    - "drive.readonly"  # Read-only access only, never write
    - "drive.file"      # Specific files only

tools:
  - name: "list_files"
    description: "List files in folder"
    params:
      folder_id:
        type: "string"
        required: true
    returns:
      type: "array"
      items:
        - id: "string"
        - name: "string"
        - type: "string" (file|folder)
        - size: "integer"
        - modified: "timestamp"

  - name: "download_file"
    description: "Download file contents"
    params:
      file_id:
        type: "string"
        required: true
      format:
        type: "string"
        enum: ["original", "pdf", "text"]
    returns:
      type: "object"
      properties:
        content: "string or binary"
        mime_type: "string"
        size: "integer"

  - name: "upload_file"
    description: "Upload file to storage"
    params:
      folder_id:
        type: "string"
      filename:
        type: "string"
      content:
        type: "binary"
    returns:
      type: "object"
      properties:
        file_id: "string"
        url: "string"

security:
  - NEVER delete files (read-only access)
  - VALIDATE file types before processing
  - SCAN for malware before accepting uploads
  - LOG all access with user/timestamp
  - ENFORCE file size limits (max 100MB)

rate_limiting:
  files_per_second: 5
  max_file_size: 100MB
  max_concurrent_downloads: 3
```

**Use when:** Need to access files from cloud storage

---

## MCP Pattern 4: Communication/Messaging MCP

```yaml
name: "slack-integration"
description: "Slack channel monitoring and messaging"
version: "1.0.0"

authentication:
  type: "SLACK_BOT_TOKEN"
  env_var: "SLACK_BOT_TOKEN"
  setup_url: "https://api.slack.com/apps"
  permissions:
    - "chat:write"
    - "channels:read"
    - "users:read"

tools:
  - name: "send_message"
    description: "Send message to Slack channel"
    params:
      channel:
        type: "string"
        required: true
      message:
        type: "string"
        required: true
      thread_ts:
        type: "string"
        description: "Reply in thread (optional)"
    returns:
      type: "object"
      properties:
        ok: "boolean"
        timestamp: "string"
        channel: "string"

  - name: "read_channel"
    description: "Get recent messages from channel"
    params:
      channel:
        type: "string"
        required: true
      limit:
        type: "integer"
        default: 50
        maximum: 1000
    returns:
      type: "array"
      items:
        - user: "string"
        - text: "string"
        - timestamp: "string"
        - reactions: "array"

  - name: "get_channel_list"
    description: "List all channels"
    returns:
      type: "array"
      items:
        - id: "string"
        - name: "string"
        - topic: "string"
        - members: "integer"

rate_limiting:
  messages_per_second: 1
  messages_per_day: 1000

error_handling:
  channel_not_found: "Return friendly error message"
  insufficient_permissions: "Return permission error"
  message_too_long: "Truncate and warn user"

security:
  - NEVER post credentials to channels
  - VALIDATE message content before sending
  - LOG all messages sent (for audit trail)
  - RESPECT user mentions (@channel warnings)
```

**Use when:** Integrating with Slack, Discord, Telegram, etc.

---

## MCP Pattern 5: Data Transformation MCP

```yaml
name: "data-pipeline"
description: "Data validation, transformation, and enrichment"
version: "1.0.0"

tools:
  - name: "validate_schema"
    description: "Validate data against JSON schema"
    params:
      data:
        type: "object"
      schema:
        type: "object"
        description: "JSON schema to validate against"
    returns:
      type: "object"
      properties:
        valid: "boolean"
        errors: "array"

  - name: "transform"
    description: "Transform data with mapping rules"
    params:
      data:
        type: "array"
      transformation:
        type: "object"
        properties:
          field_mappings:
            type: "object"
          filters:
            type: "array"
          aggregations:
            type: "array"
    returns:
      type: "array"

  - name: "enrich"
    description: "Enrich data with external sources"
    params:
      data:
        type: "array"
      enrichment_source:
        type: "string"
        enum: ["geo_lookup", "category_map", "price_db"]
    returns:
      type: "array"

error_handling:
  schema_mismatch: "Return validation errors with field names"
  transformation_error: "Return error location and suggestion"
  enrichment_timeout: "Return partial results with warning"
```

**Use when:** Need data validation and transformation pipelines

---

## MCP Pattern 6: Authentication-Protected MCP

```yaml
name: "enterprise-api"
description: "Enterprise API with OAuth2 authentication"
version: "1.0.0"

authentication:
  type: "OAUTH2"
  client_id_env: "ENTERPRISE_CLIENT_ID"
  client_secret_env: "ENTERPRISE_CLIENT_SECRET"
  token_url: "https://auth.enterprise.com/oauth/token"
  scopes:
    - "read:data"
    - "write:reports"
  token_cache:
    enabled: true
    ttl: 3600

tools:
  - name: "get_user_data"
    description: "Get user profile and data"
    params:
      user_id:
        type: "string"
    requires_scope: "read:data"
    returns:
      type: "object"

  - name: "create_report"
    description: "Create new report"
    params:
      title:
        type: "string"
      data:
        type: "object"
    requires_scope: "write:reports"
    returns:
      type: "object"
      properties:
        report_id: "string"
        url: "string"

rate_limiting:
  token_refresh_threshold: 300  # Refresh 5min before expiry
  retry_on_401: true
  max_retries: 2

security:
  - CACHE tokens securely (encrypted)
  - VALIDATE token expiry before use
  - NEVER log full tokens (log hash only)
  - ENFORCE scopes (don't request unnecessary permissions)
  - HANDLE token revocation gracefully
```

**Use when:** Integrating with OAuth2-protected services

---

## MCP Pattern 7: Real-Time Stream MCP

```yaml
name: "event-stream"
description: "Real-time event streaming from service"
version: "1.0.0"

tools:
  - name: "subscribe_to_events"
    description: "Subscribe to real-time event stream"
    params:
      event_type:
        type: "string"
        enum: ["user_activity", "system_events", "alerts"]
      filters:
        type: "object"
    streaming: true
    returns:
      type: "stream"
      items:
        - timestamp: "string"
        - event_type: "string"
        - data: "object"

  - name: "unsubscribe"
    description: "Unsubscribe from event stream"
    params:
      stream_id:
        type: "string"

backpressure_handling:
  buffer_size: 1000
  overflow_strategy: "drop_oldest"
  monitor_latency: true

error_handling:
  connection_lost: "Auto-reconnect with exponential backoff"
  stream_timeout: "Reopen connection after 60s"
  buffer_overflow: "Drop oldest messages, log warning"
```

**Use when:** Need real-time data streams

---

## MCP Pattern 8: AI/LLM MCP

```yaml
name: "llm-service"
description: "External LLM service integration"
version: "1.0.0"

authentication:
  type: "API_KEY"
  env_var: "EXTERNAL_LLM_KEY"

tools:
  - name: "generate"
    description: "Generate text using external LLM"
    params:
      prompt:
        type: "string"
      model:
        type: "string"
        enum: ["gpt-4", "claude-3-opus", "mistral-large"]
      temperature:
        type: "number"
        minimum: 0
        maximum: 2
        default: 0.7
      max_tokens:
        type: "integer"
        default: 1000
    returns:
      type: "object"
      properties:
        text: "string"
        tokens_used: "integer"
        model: "string"

rate_limiting:
  tokens_per_minute: 100000
  requests_per_second: 10

cost_tracking:
  track_tokens: true
  alert_on_budget: 1000  # Alert at $1000 spend
  monthly_cap: 5000      # Hard limit at $5000

error_handling:
  overloaded: "Queue request, retry in 30s"
  rate_limit: "Use exponential backoff"
  invalid_prompt: "Return detailed error message"
  budget_exceeded: "Fail with clear message"

security:
  - LOG all prompts (for audit)
  - MASK sensitive data in prompts
  - VALIDATE output before using
  - PREVENT prompt injection in parameters
```

**Use when:** Integrating with external LLM services

---

## MCP Pattern 9: Multi-MCP Orchestration

```yaml
name: "research-orchestrator"
description: "Coordinates multiple MCPs for research workflow"
version: "1.0.0"

required_mcps:
  - "pubmed-api"        # Search papers
  - "patent-database"   # Search patents
  - "file-storage"      # Store results
  - "database-postgres" # Track searches

workflow:
  step_1:
    name: "search_papers"
    mcp: "pubmed-api"
    tool: "search"
    params_from_user: ["query", "year_range"]
    
  step_2:
    name: "search_patents"
    mcp: "patent-database"
    tool: "search"
    params_from: ["step_1.query"]
    
  step_3:
    name: "aggregate_results"
    mcp: "database-postgres"
    tool: "insert"
    params_from: ["step_1.results", "step_2.results"]
    
  step_4:
    name: "store_results"
    mcp: "file-storage"
    tool: "upload_file"
    params_from: ["step_3.data"]

error_propagation:
  step_1_fails: "Stop entire workflow, return error"
  step_2_fails: "Continue with partial results"
  step_3_fails: "Return step 1+2 results without storage"
  step_4_fails: "Log error, results still accessible"

security:
  - VALIDATE data between MCPs
  - CHECK for credential leaks
  - LOG workflow execution
  - IMPLEMENT checkpoints for long workflows
```

**Use when:** Combining multiple MCPs in complex workflows

---

## MCP Pattern 10: Fallback / High Availability MCP

```yaml
name: "search-with-fallback"
description: "Search with automatic fallback services"
version: "1.0.0"

primary_mcp: "google-search"
fallback_mcps:
  - "bing-search"
  - "duckduckgo-search"
  - "local-index"      # Last resort: offline index

tools:
  - name: "search"
    description: "Search with automatic fallback"
    params:
      query:
        type: "string"
    implementation:
      - try: "primary_mcp.search()"
        on_failure:
          - return_error: "HTTP 429 (rate limit)"
            action: "wait 60s, try again"
          - return_error: "HTTP 5xx (service down)"
            action: "try fallback_mcp[0]"
          - return_error: "HTTP 404 (not found)"
            action: "try fallback_mcp[1]"
      - try: "fallback_mcps[0].search()"
        on_failure:
          - action: "try fallback_mcps[1]"
      - try: "fallback_mcps[1].search()"
        on_failure:
          - action: "try fallback_mcps[2]"
      - try: "fallback_mcps[2].search()"
        on_failure:
          - return_error: "All search sources unavailable"

metrics:
  track_failures_by_source: true
  alert_if_primary_down: true
  maintain_health_checks: true
```

**Use when:** Need high availability / fallback behavior

---

## MCP Decision Matrix

| Need | MCP Pattern | Example |
|------|------------|---------|
| Database access | Simple Database | Postgres queries |
| External API | REST API Integration | PubMed, Twitter |
| File storage | File System | Google Drive, S3 |
| Chat/Messaging | Communication | Slack, Discord |
| Data validation | Data Transformation | Schema validation |
| OAuth APIs | Authentication-Protected | Salesforce, HubSpot |
| Real-time data | Real-Time Stream | Kafka, WebSocket |
| External LLM | AI/LLM | OpenAI, Anthropic API |
| Multiple sources | Multi-MCP Orchestration | Research system |
| Reliability | Fallback / HA | Search with fallbacks |

---

**End MCP Patterns Reference**
