# API design review by file

Entries 1–11 come from the supplied diagram. Entry 12 is a suggested addition because the diagram stops at 11.

Consider all twelve for each new or modified API file. Identify the responsible route, service, client, middleware, infrastructure or test. Check for coverage elsewhere. Group decisions by file as existing, proposed or inapplicable. Summarize shared exclusions. For proposals explain the current problem, cost or consumer impact and verification. Avoid implementing all patterns by default.

| # | Pattern | When to propose it and what to verify |
|---|---|---|
| 1 | RESTful Resources | For resource-oriented HTTP routes, align nouns and methods with the contract. Test method, path and response. |
| 2 | API Versioning | For breaking changes, compare compatible evolution with a new version. Verify existing consumers during migration. |
| 3 | Pagination | For growing collections, use stable ordering, explicit bounds and contract-compatible cursors or pages. Test ties, final pages and duplicates. |
| 4 | Consistent Errors | For divergent errors, reuse the shared mapper. Verify status and public schema without leaking internals. |
| 5 | Idempotency Keys | For repeatable side effects, scope keys to caller and operation, record atomically and detect conflicting payloads. Test concurrent retries and a single effect. |
| 6 | Conditional Requests | For repeated reads with reliable validators, consider ETag and If-None-Match. Test changed and unchanged content and per-user variants. |
| 7 | Rate Limiting | For saturation or quotas, locate shared enforcement. Test the boundary and excess response with retry guidance where applicable. |
| 8 | Async Request-Reply | For long-running work, consider acceptance with a job ID and status URL. Test creation, completion and failure. |
| 9 | API Gateway | For duplicated entry policies across services, inspect the existing gateway. Check routing and access. Avoid adding infrastructure for one isolated route. |
| 10 | Webhooks | For external event consumers, define delivery, signatures and deduplication. Test invalid signatures, repeats and delivery failures. |
| 11 | Circuit Breaker | For cascading failures from unstable dependencies, inspect client timeouts and policy. Test opening, fast failure and controlled recovery. |
| 12 | Filtering and Sorting (suggested addition) | For subsets or custom ordering, allow supported fields and stable order. Test invalid filters and consistency across pages. |

Example: when order creation supports retries, the route receives the key, the service ensures one effect and the test simulates concurrent requests. Reuse existing error middleware. One endpoint change alone does not justify a gateway.
