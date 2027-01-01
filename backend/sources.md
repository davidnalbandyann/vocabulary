# Backend sources

<!-- api-design:start -->

## API design

| Source | Used for | Checked |
| --- | --- | --- |
| [IETF, RFC 2104](https://www.rfc-editor.org/rfc/rfc2104.html) | Webhook signature | Read |
| [IETF, RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html) | Rate limit response | Read |
| [IETF, RFC 8594](https://www.rfc-editor.org/rfc/rfc8594.html) | Sunset header | Read |
| [IETF, RFC 9110, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html) | Long-running operation | Read |
| [IETF, RFC 9110, Conditional Requests](https://www.rfc-editor.org/rfc/rfc9110.html) | Conditional request | Read |
| [IETF, RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | Resource-oriented URL | Read |
| [IETF, RFC 9457, Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) | Problem details | Read |
| [IETF, RFC 9745](https://www.rfc-editor.org/rfc/rfc9745.html) | Sunset header | Read |
| [Node.js, crypto.timingSafeEqual](https://nodejs.org/api/crypto.html) | Webhook signature | Excerpt |
| [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) | Contract-first | Excerpt |
| [PostgreSQL, LIMIT and OFFSET](https://www.postgresql.org/docs/current/queries-limit.html) | Cursor pagination | Read |

<!-- api-design:end -->

<!-- data-modeling:start -->

## Data modeling

| Source | Used for | Checked |
| --- | --- | --- |
| [IETF, RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html) | Time-ordered UUID | Read |
| [PostgreSQL, Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) | Check constraint | Read |
| [PostgreSQL, Date/Time Types](https://www.postgresql.org/docs/current/datatype-datetime.html) | Time zone storage | Read |
| [PostgreSQL, Exclusion Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) | Exclusion constraint | Read |
| [PostgreSQL, Identity Columns](https://www.postgresql.org/docs/current/ddl-identity-columns.html) | Surrogate key | Read |
| [PostgreSQL, Numeric Types](https://www.postgresql.org/docs/current/datatype-numeric.html) | Money as integer | Read |
| [PostgreSQL, Partial Indexes](https://www.postgresql.org/docs/current/indexes-partial.html) | Soft delete | Read |
| [PostgreSQL, Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | Tenant isolation | Read |

<!-- data-modeling:end -->

<!-- databases:start -->

## Databases

| Source | Used for | Checked |
| --- | --- | --- |
| [PostgreSQL, CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html) | Online migration | Read |
| [PostgreSQL, Continuous Archiving and PITR](https://www.postgresql.org/docs/current/continuous-archiving.html) | Point-in-time recovery | Read |
| [PostgreSQL, INSERT](https://www.postgresql.org/docs/current/sql-insert.html) | Upsert | Read |
| [PostgreSQL, Log-Shipping Standby Servers](https://www.postgresql.org/docs/current/warm-standby.html) | Read replica | Read |
| [PostgreSQL, Multicolumn Indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html) | Composite index | Read |
| [PostgreSQL, Table Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html) | Partitioning | Read |
| [PostgreSQL, Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) | Isolation level | Read |
| [PostgreSQL, Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html) | Transaction | Read |
| [PostgreSQL, Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) | Query plan | Read |

<!-- databases:end -->

<!-- caching:start -->

## Caching

| Source | Used for | Checked |
| --- | --- | --- |
| [IETF, RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html) | Negative caching | Read |
| [MDN, Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control) | Cache-Control directives | Read |
| [Redis, Key eviction](https://redis.io/docs/latest/develop/reference/eviction/) | Eviction policy | Excerpt |

<!-- caching:end -->

<!-- distributed-systems:start -->

## Distributed systems

| Source | Used for | Checked |
| --- | --- | --- |
| [Google SRE, Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | Timeout budget, Exponential backoff with jitter | Read |

<!-- distributed-systems:end -->

<!-- reliability-and-scaling:start -->

## Reliability and scaling

| Source | Used for | Checked |
| --- | --- | --- |
| [Google SRE, Embracing Risk](https://sre.google/sre-book/embracing-risk/) | Error budget | Read |
| [Google SRE, Handling Overload](https://sre.google/sre-book/handling-overload/) | Load shedding | Read |
| [Google SRE, Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) | Service level objective | Read |
| [Kubernetes, Pod Lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) | Graceful shutdown | Excerpt |
| [Kubernetes, Probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) | Liveness and readiness | Excerpt |

<!-- reliability-and-scaling:end -->

<!-- testing-and-deployment:start -->

## Testing and deployment

| Source | Used for | Checked |
| --- | --- | --- |
| [Build, release, run](https://12factor.net/build-release-run) | Immutable artifact | Excerpt |
| [DORA, Trunk-based development](https://dora.dev/capabilities/trunk-based-development/) | Trunk-based development | Excerpt |
| [Google SRE, Canarying Releases](https://sre.google/workbook/canarying-releases/) | Canary release | Read |
| [Pact, Introduction](https://docs.pact.io/) | Contract test | Excerpt |
| [Stryker Mutator](https://stryker-mutator.io/docs/) | Mutation test | Excerpt |
| [fast-check, Introduction](https://fast-check.dev/docs/introduction/) | Property-based test | Excerpt |

<!-- testing-and-deployment:end -->
