# 📡 MCP SERVER DESIGN PATTERNS

Reference patterns for designing MCP (Model Context Protocol) servers.

---

## Pattern 1: Database MCP Server

**Use**: When connecting to databases (PostgreSQL, MySQL, MongoDB, etc.)

```yaml
mcp_server: "{database}-mcp"
type: "database_connector"

capabilities:
  - query: "Execute read queries"
  - create: "Insert new records"
  - update: "Modify existing records"
  - delete: "Remove records (requires approval)"
  - schema: "Get database schema"

tools:
  - name: "query_database"
    description: "Execute SELECT queries"
    params:
      table: "table name"
      filters: "WHERE clause conditions"
      limit: "max results (default 100)"
    returns: "array of records"
    
  - name: "create_record"
    description: "Insert new record"
    requires_approval: true
    params:
      table: "target table"
      data: "fields and values"
    returns: "created record with ID"
    
  - name: "update_record"
    description: "Update existing record"
    requires_approval: true
    params:
      table: "target table"
      id: "record ID"
      updates: "fields to update"
    returns: "updated record"

error_handling:
  connection_timeout: "30 seconds, retry 3x"
  query_timeout: "60 seconds"
  connection_lost: "return error, don't retry destructive ops"
  
performance:
  connection_pool: "10 connections"
  query_cache: "1 hour TTL"
  batch_size: "1000 records"
  
security:
  authentication: "Environment variables (DB_USER, DB_PASS)"
  encryption: "SSL/TLS for connection"
  rate_limiting: "100 queries per minute"
  audit_logging: "All write operations logged"
```

---

## Pattern 2: REST API MCP Server

**Use**: When connecting to external REST APIs (Slack, GitHub, PubMed, etc.)

```yaml
mcp_server: "{api-name}-mcp"
type: "rest_api_connector"
base_url: "{api endpoint}"

authentication:
  type: "api_key | oauth2 | bearer_token"
  credential_env_var: "{API_KEY, OAUTH_TOKEN, etc.}"
  headers:
    Authorization: "Bearer {token}"
    Content-Type: "application/json"

tools:
  - name: "search_{resource}"
    description: "Search {resource} in {API}"
    params:
      query: "search terms"
      max_results: "1-100 (default 10)"
      filters: "optional filters"
    endpoint: "GET /search"
    returns: "array of results"
    
  - name: "get_{resource}"
    description: "Retrieve specific {resource}"
    params:
      id: "resource identifier"
    endpoint: "GET /{id}"
    returns: "resource details"
    
  - name: "create_{resource}"
    description: "Create new {resource}"
    requires_approval: true
    params:
      name: "resource name"
      description: "resource description"
      metadata: "optional metadata"
    endpoint: "POST /"
    returns: "created resource"

resilience:
  retry_policy: "exponential backoff (1s, 2s, 4s, 8s)"
  max_retries: 3
  timeout_per_request: "30 seconds"
  circuit_breaker: "open after 5 consecutive failures"
  fallback: "return cached result if available"

rate_limiting:
  strategy: "token bucket"
  requests_per_minute: "100 (per API limits)"
  concurrent_requests: "5"
  batch_operations: "50 items per batch"

caching:
  strategy: "TTL-based with invalidation"
  ttl_default: "1 hour"
  ttl_by_endpoint:
    GET: "1 hour"
    POST: "5 minutes"
    DELETE: "no cache"

error_mapping:
  429: "Rate limited → exponential backoff"
  401: "Unauthorized → check credentials"
  403: "Forbidden → insufficient permissions"
  404: "Not found → return empty"
  500: "Server error → retry with backoff"
```

---

## Pattern 3: File Storage MCP Server

**Use**: When connecting to file storage (S3, Google Drive, Azure Blob, etc.)

```yaml
mcp_server: "{storage}-mcp"
type: "file_storage_connector"

capabilities:
  - list: "List files and directories"
  - read: "Read file contents"
  - write: "Upload files"
  - delete: "Remove files"
  - share: "Generate shared links"

tools:
  - name: "list_files"
    description: "List files in {storage}"
    params:
      path: "directory path"
      recursive: "include subdirectories"
      filter: "file pattern (e.g., *.pdf)"
    returns: "array of files with metadata"
    
  - name: "read_file"
    description: "Read file contents"
    params:
      path: "file path"
      format: "text | binary | stream"
    returns: "file contents"
    
  - name: "write_file"
    description: "Upload file"
    requires_approval: false
    params:
      path: "target path"
      content: "file contents"
      metadata: "optional metadata"
    returns: "upload status"
    
  - name: "delete_file"
    description: "Remove file"
    requires_approval: true
    params:
      path: "file to delete"
      permanent: "bypass trash"
    returns: "deletion status"

authentication:
  type: "service_account | oauth2 | credentials_file"
  credentials_env_var: "{STORAGE_CREDENTIALS}"
  permissions: "read, write, delete (scoped)"

access_control:
  read_only: "true | false"
  allowed_paths: ["/documents", "/data", "/uploads"]
  denied_paths: ["/admin", "/system", "/private"]

storage_limits:
  max_file_size: "100 MB"
  max_concurrent_uploads: "5"
  quota_per_user: "10 GB"

performance:
  streaming: "enabled for files > 10 MB"
  compression: "gzip for text files"
  cache: "metadata cache with 1 hour TTL"
  batch_operations: "support bulk delete/move"

security:
  encryption: "enabled at rest"
  virus_scanning: "enabled on upload"
  audit_logging: "all access logged"
  ip_whitelist: "optional"
```

---

## Pattern 4: Communication MCP Server

**Use**: When connecting to communication platforms (Slack, Discord, Email, etc.)

```yaml
mcp_server: "{platform}-mcp"
type: "communication_connector"

capabilities:
  - send: "Send messages"
  - read: "Read messages and history"
  - react: "Add reactions to messages"
  - upload: "Share files"
  - create_channel: "Create new channel/conversation"

tools:
  - name: "send_message"
    description: "Send message to {channel/user}"
    params:
      recipient: "channel ID or user ID"
      message: "message text (markdown supported)"
      thread: "optional parent message ID"
      attachments: "optional files to attach"
    returns: "message ID, timestamp"
    
  - name: "read_messages"
    description: "Read message history"
    params:
      channel: "channel ID"
      limit: "max messages (default 50)"
      since: "timestamp filter"
    returns: "array of messages"
    
  - name: "react_to_message"
    description: "Add emoji reaction"
    params:
      message_id: "message to react to"
      emoji: "emoji name or unicode"
    returns: "reaction status"

authentication:
  type: "bot_token | webhook_url | oauth2"
  credential_env_var: "{SLACK_BOT_TOKEN, DISCORD_TOKEN}"
  scopes: ["chat:write", "chat:read", "reactions:write"]

rate_limiting:
  messages_per_minute: "60"
  file_uploads_per_hour: "100"
  channel_creation_per_day: "10"

threading:
  support: "true"
  preserve_context: "include parent message in response"

formatting:
  markdown: "supported"
  mention_format: "@username or @channel"
  link_format: "https://... or <https://...>"

error_recovery:
  message_too_long: "split into multiple messages"
  rate_limited: "queue message for later"
  channel_not_found: "return error with suggestion"
  permission_denied: "return specific error"

audit_logging:
  all_messages_logged: true
  sensitive_data_redacted: true
  retention_policy: "90 days"
```

---

## Pattern 5: Data Processing MCP Server

**Use**: When creating MCP servers for data transformation and analysis

```yaml
mcp_server: "{processor}-mcp"
type: "data_processing_engine"

capabilities:
  - transform: "Apply data transformations"
  - analyze: "Generate analytical insights"
  - validate: "Check data quality"
  - export: "Export data in different formats"

tools:
  - name: "transform_data"
    description: "Apply transformation to data"
    params:
      data: "input data (JSON/CSV)"
      transformation: "transformation type"
      config: "transformation config"
    returns: "transformed data"
    
  - name: "analyze_data"
    description: "Generate analysis report"
    params:
      data: "input data"
      analysis_type: "statistical | trend | anomaly"
      metrics: "specific metrics to calculate"
    returns: "analysis results"
    
  - name: "validate_data"
    description: "Check data quality"
    params:
      data: "input data"
      schema: "expected schema"
      rules: "validation rules"
    returns: "validation report with errors/warnings"

processing:
  timeout: "300 seconds for large datasets"
  max_batch_size: "10,000 records"
  streaming: "enabled for large files"
  parallelization: "4 parallel workers"

performance:
  caching: "cache intermediate results"
  compression: "compress large outputs"
  optimization: "vectorize calculations where possible"

error_handling:
  invalid_input: "return detailed validation error"
  timeout: "return partial results with warning"
  out_of_memory: "process in batches and retry"
```

---

## Pattern 6: Search & Retrieval MCP Server

**Use**: When creating vector search or full-text search MCPs

```yaml
mcp_server: "search-mcp"
type: "search_and_retrieval"

capabilities:
  - index: "Index documents"
  - search: "Semantic or full-text search"
  - retrieve: "Get document by ID"
  - delete: "Remove from index"

tools:
  - name: "index_documents"
    description: "Add documents to search index"
    params:
      documents: "array of {id, title, content, metadata}"
      index_type: "semantic | full-text | hybrid"
    returns: "indexing status"
    
  - name: "search"
    description: "Search indexed documents"
    params:
      query: "search query"
      limit: "max results (default 10)"
      filters: "optional metadata filters"
      search_type: "semantic | full-text | hybrid"
    returns: "array of results with scores"
    
  - name: "retrieve"
    description: "Get specific document"
    params:
      doc_id: "document ID"
    returns: "full document"

search_engines:
  semantic:
    model: "text-embedding-3-small"
    embedding_dims: 1536
    similarity_threshold: 0.7
    
  full_text:
    algorithm: "BM25"
    language: "english"
    stemming: true

performance:
  indexing_batch_size: "1000 documents"
  query_timeout: "5 seconds"
  result_cache: "1 hour TTL"
  index_refresh: "real-time or batched"

metadata_support:
  trackable: ["source", "date", "author", "category"]
  filterable: true
  aggregatable: true
```

---

## Pattern 7: Authentication & Authorization MCP Server

**Use**: When creating authorization/permission management MCPs

```yaml
mcp_server: "auth-mcp"
type: "authentication_authorization"

capabilities:
  - verify_token: "Validate JWT or session token"
  - check_permission: "Check user permissions"
  - list_roles: "Get available roles"
  - grant_access: "Grant permission to user"

tools:
  - name: "verify_token"
    description: "Verify and decode authentication token"
    params:
      token: "JWT or session token"
    returns: "{user_id, roles, permissions, valid}"
    
  - name: "check_permission"
    description: "Verify user has permission"
    params:
      user_id: "user identifier"
      action: "action to check"
      resource: "resource being accessed"
    returns: "{permitted: bool, reason: string}"
    
  - name: "grant_access"
    description: "Grant permission to user"
    params:
      user_id: "target user"
      role: "role to grant"
      duration: "optional expiry"
    returns: "grant status"

token_validation:
  algorithm: "RS256"
  issuer_verification: true
  expiry_check: true
  signature_validation: true

rbac:
  roles:
    admin: ["read", "write", "delete", "grant_access"]
    editor: ["read", "write"]
    viewer: ["read"]
  default_role: "viewer"

permission_levels:
  level_1: "read"
  level_2: "write"
  level_3: "delete"
  level_4: "admin"
```

---

## Pattern 8: Monitoring & Observability MCP Server

**Use**: When creating monitoring and logging MCPs

```yaml
mcp_server: "observability-mcp"
type: "monitoring_and_observability"

capabilities:
  - log_event: "Write structured log"
  - get_metrics: "Query metrics"
  - get_traces: "Get distributed traces"
  - alert: "Create alert"

tools:
  - name: "log_event"
    description: "Write structured log entry"
    params:
      level: "DEBUG | INFO | WARN | ERROR"
      message: "log message"
      context: "additional context"
      metadata: "optional metadata"
    
  - name: "get_metrics"
    description: "Query system metrics"
    params:
      metric_name: "metric to retrieve"
      time_range: "start and end timestamps"
    returns: "metric values over time"
    
  - name: "create_alert"
    description: "Create alert for threshold"
    params:
      alert_name: "alert name"
      condition: "when to trigger"
      recipients: "who to notify"

logging:
  format: "structured JSON"
  retention: "90 days"
  sampling: "100% for errors, 1% for debug"

metrics:
  collection_interval: "1 minute"
  aggregation: "1 hour"
  retention: "1 year"

tracing:
  sampling_rate: "1% (adjustable)"
  trace_retention: "7 days"
```

---

Customize these patterns for your specific MCP server needs.
